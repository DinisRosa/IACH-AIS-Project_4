"""Funções do notebook `codigo/src/pipeline.ipynb` (REV-094): o projeto a correr, passo a passo.

Ao contrário de `reproducao.ipynb`, que confere os números com os originais, o pipeline mostra o que o
projeto faz em cada passo: dados, divisão, limpeza, preparação, treino (por omissão carrega os modelos já
treinados, para não demorar), escolha do modelo, medição final, pós-processamento e o gráfico de uma viagem.
Usa as mesmas funções do projeto (`reproduce.py` e os módulos de cada pasta); nada aqui escolhe nem ajusta
o que quer que seja: a escolha do modelo aplica a regra já declarada no protocolo.

Conjuntos reservados: ler o `test` ou o `validation` exige `codigo/configs/authorizations/pipeline.json`
(as mesmas condições da autorização de `reproducao.ipynb`) e cada leitura fica em `results/access_log.jsonl`.
"""
from __future__ import annotations

import io
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ais.avaliacao.metrics import class_metrics
from ais.cnn_comum.artifacts import save_checkpoint
from ais.cnn_comum.data import INPUT_CHANNELS
from ais.galeria_viagens.build_trip_gallery import draw_trip
from ais.medicao_final.final_validation import choose_model
from ais.modelo_janelas.windows import calculate_stride, expected_steps_per_epoch, window_starts
from ais.pos_processamento.postproc_validation import THRESHOLD, apply_filter, measure, order_points
from ais.pos_processamento.postprocessing import gaussian_kernel
from ais.reproducao import reproduce as rp

AUTH = "codigo/configs/authorizations/pipeline.json"
FILTER_SIZE = 301  # janela do filtro (codigo/configs/postproc_protocol_v2.json)
SPLIT_NAMES = {"train": "treino", "test": "teste", "validation": "validação"}

# O que cada modelo é e como se treina fora do notebook.
TRAINING = {
    "baseline": {
        "descricao": "CNN 1D sobre a viagem completa (uma viagem por passo)",
        "funcao": "ais.cnn_comum.training.train_model",
        "programa": "python -m ais.modelo_baseline.train_baseline codigo/configs/phase1_select.json",
        "duracao": "demoraria cerca de 10 a 25 minutos até à época 162; o treino original fez 300 épocas",
    },
    "J0": {
        "descricao": "a mesma CNN sobre janelas de 64 pontos, sem sobreposição",
        "funcao": "ais.modelo_janelas.windows.train_window_epoch (uma chamada por época)",
        "programa": "python -m ais.modelo_janelas.train_windows codigo/configs/windows_j0.json",
        "duracao": "demoraria cerca de 1 minuto até à época 8; o treino original fez 300 épocas",
    },
    "J50": {
        "descricao": "a mesma CNN sobre janelas de 64 pontos, com 50 % de sobreposição",
        "funcao": "ais.modelo_janelas.windows.train_window_epoch (uma chamada por época)",
        "programa": "python -m ais.modelo_janelas.train_windows codigo/configs/windows_j50.json",
        "duracao": "demoraria cerca de 1 minuto até à época 4; o treino original fez 300 épocas",
    },
}


def _comma(x: float) -> str:
    """Formata um número com vírgula decimal, sem zeros desnecessários."""
    return f"{x:g}".replace(".", ",")


def find_root(start: Path | None = None) -> Path:
    """A pasta do projeto (a que tem `codigo/src/ais` e `codigo/modelos/`), a partir da pasta atual ou de uma acima."""
    start = Path(start or Path.cwd()).resolve()
    for folder in (start, *start.parents):
        if (folder / "codigo" / "src" / "ais").is_dir() and (folder / "codigo" / "modelos").is_dir():
            return folder
    raise RuntimeError("Não encontrei a pasta do projeto (com codigo/src/ais e codigo/modelos/); abrir o notebook dentro dela.")


# ----------------------------------------------------------------------------- 1. dados
def data_overview(csv_path: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """As primeiras linhas do CSV original e um resumo (pontos, viagens, navios, período, rótulos)."""
    raw = pd.read_csv(csv_path, dtype={"id": str})
    t = pd.to_datetime(raw["t"])
    labels = raw["label"].value_counts()
    summary = {
        "pontos (linhas)": len(raw),
        "viagens (IDs)": raw["id"].nunique(),
        "navios": raw["id"].str.rsplit("-", n=1).str[0].nunique(),
        "colunas": raw.shape[1],
        "primeiro registo": str(t.min()),
        "último registo": str(t.max()),
        **{f"pontos com o rótulo {k}": int(v) for k, v in labels.items()},
    }
    return raw.head(5), pd.Series(summary, name="valor").to_frame()


# ----------------------------------------------------------------------------- 2. divisão
def split_overview(csv_path: Path, root: Path) -> pd.DataFrame:
    """Refaz a divisão por viagem (70/15/15, seed 42) e devolve viagens e pontos por conjunto."""
    s = rp.check_split(csv_path, root)
    return pd.DataFrame({SPLIT_NAMES[k]: {"viagens": s[f"ids_{k}"], "pontos": s[f"rows_{k}"]}
                         for k in ("train", "test", "validation")}).T


# ----------------------------------------------------------------------------- 3. limpeza e recálculo
def clean_all(csv_path: Path, root: Path, log=print) -> dict[str, pd.DataFrame]:
    """Base limpa de cada conjunto: recalcula tempo, distância, velocidade, rumo e variação de rumo."""
    bases = {}
    for split in ("train", "test", "validation"):
        log(f"A limpar e a recalcular o conjunto de {SPLIT_NAMES[split]}...")
        bases[split], _ = rp.prepare_split(split, csv_path, root, auth=AUTH)
    log("Feito.")
    return bases


def cleaning_example(df: pd.DataFrame, trip_id: str | None = None, n: int = 6) -> pd.DataFrame:
    """As primeiras linhas de uma viagem com os valores recalculados (NaN = não há ponto anterior)."""
    trip_id = trip_id or df["id"].iloc[0]
    cols = {"t": "tempo", "x": "x (m)", "y": "y (m)", "time_gap_calc_s": "intervalo (s)",
            "distance_gap_calc_m": "distância (m)", "speed_calc_mps": "velocidade (m/s)",
            "bearing_calc_deg": "rumo (°)", "signed_turn_calc_deg": "variação de rumo (°)",
            "distanceToShore": "distância à costa", "label": "rótulo"}
    return df.loc[df["id"] == trip_id, list(cols)].head(n).rename(columns=cols).reset_index(drop=True)


# ----------------------------------------------------------------------------- 4 e 5. preparação e rede
def network_overview() -> pd.DataFrame:
    """Tabela com o resumo da rede: canais de entrada, parâmetros, campo recetivo e saída.

    Usa `rp.model_description()`; serve para o notebook do pipeline.
    """
    d = rp.model_description()
    return pd.Series({"canais de entrada": ", ".join(d["canais_de_entrada"]),
                      "parâmetros": d["parametros"],
                      "campo recetivo (pontos)": d["campo_recetivo"],
                      "saída": "um logit por ponto; probabilidade de pesca = sigmoide(logit)"},
                     name="valor").to_frame()


def windows_overview(models: dict, train_df: pd.DataFrame) -> pd.DataFrame:
    """Para J0 e J50: comprimento, sobreposição, passo, número de janelas no treino e passos por época."""
    lengths = train_df.groupby("id", sort=False).size()
    rows = {}
    for name in ("J0", "J50"):
        cfg = models[name]["checkpoint"]["config"]
        stride = calculate_stride(cfg["window_length"], cfg["overlap"])
        n_windows = int(sum(len(window_starts(int(n), cfg["window_length"], stride)) for n in lengths))
        rows[name] = {"comprimento L": cfg["window_length"], "sobreposição": f"{cfg['overlap']:.0%}",
                      "passo": stride, "janelas no treino": n_windows, "janelas por lote": cfg["batch_size"],
                      "passos por época": expected_steps_per_epoch(n_windows, cfg["batch_size"])}
    return pd.DataFrame(rows).T


# ----------------------------------------------------------------------------- 6 a 8. treino
def train_step(name: str, models: dict, train_df: pd.DataFrame, train: bool = False, root: Path = rp.ROOT,
               log=print) -> None:
    """Treina um modelo, ou (por omissão) explica como se treina e usa o já treinado de `codigo/modelos/`.

    Com `train=True` treina de verdade, só com o treino, com a configuração e a seed do modelo guardado,
    até à mesma época; o novo modelo fica em `results/pipeline/` e passa a ser o usado nos passos seguintes.
    """
    info, m = TRAINING[name], models[name]
    cfg = m["checkpoint"]["config"]
    log(f"A treinar {name}: {info['descricao']}.")
    log(f"  Função de treino: {info['funcao']}")
    log(f"  Programa:         {info['programa']}")
    log(f"  Configuração:     seed {cfg['seed']}, Adam com taxa {_comma(cfg['lr'])}, só as 87 viagens de treino")
    if not train:
        log(f"  O treino NÃO corre aqui: {info['duracao']}.")
        log(f"  Em vez disso, usa-se o modelo já treinado: codigo/modelos/{m['ficheiro']} "
            f"(época {m['epoca']}, limiar {_comma(m['limiar'])}).")
        return
    log(f"  A treinar agora ({info['duracao'].removeprefix('demoraria ')})...")
    model, scaler, _, epochs = rp.train_like_frozen(name, models, train_df, log=lambda s: None)
    path = Path(root) / "results" / "pipeline" / f"{name}.pt"
    save_checkpoint(path, model, None, cfg, scaler, epochs, {}, INPUT_CHANNELS)
    models[name] = {**m, "caminho": path, "modelo": model}
    log(f"  Treinado até à época {epochs}; guardado em {path.relative_to(root)} e usado a seguir.")


# ----------------------------------------------------------------------------- 9 e 10. escolha e medição
def compare_on_test(models: dict, test_df: pd.DataFrame) -> tuple[dict, pd.DataFrame, str]:
    """Os três modelos no teste; o melhor pela regra do protocolo (maior F1 médio; empate: exatidão)."""
    predictions, metrics = rp.evaluate_models(models, test_df)
    best, ranking = choose_model({n: m["ponto"] for n, m in metrics.items()})
    table = rp.metrics_table(metrics)
    table.insert(0, "F1 médio", [round(next(r["f1_medio_por_ponto_no_test"] for r in ranking if r["modelo"] == n), 3)
                                 for n in table.index])
    return predictions, table.sort_values("F1 médio", ascending=False), best


def final_measurement(models: dict, validation_df: pd.DataFrame, name: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Mede o modelo `name` na validação; devolve as previsões e a tabela de métricas.

    A tabela leva ainda a exatidão da classe maioritária, como referência.
    """
    predictions, metrics = rp.evaluate_models(models, validation_df, names=(name,))
    table = rp.metrics_table(metrics)
    table.insert(1, "classe maioritária", round(metrics[name]["ponto"]["global"]["accuracy_maioritaria"], 4))
    return predictions[name], table


# ----------------------------------------------------------------------------- 11. pós-processamento
def plot_kernel(size: int = FILTER_SIZE) -> bytes:
    """A janela gaussiana do filtro (o peso de cada vizinho na média, σ = tamanho/6), como imagem PNG."""
    w = gaussian_kernel(size, size / 6)
    h = size // 2
    fig, ax = plt.subplots(figsize=(6, 2.4))
    ax.fill_between(np.arange(-h, h + 1), w, color="#3a3a3a", alpha=0.85, lw=0)
    ax.set_xlabel("posição do vizinho em relação ao ponto (pontos)")
    ax.set_ylabel("peso")
    ax.set_title(f"Janela gaussiana: {size} pontos, σ = {_comma(round(size / 6, 1))}", fontsize=10)
    fig.tight_layout()
    buffer = io.BytesIO()
    fig.savefig(buffer, format="png", dpi=130)
    plt.close(fig)
    return buffer.getvalue()


def postprocess(pred: pd.DataFrame, size: int = FILTER_SIZE) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Aplica o filtro às probabilidades da baseline e mede antes e depois."""
    filtered = apply_filter(order_points(pred), THRESHOLD, gaussian_kernel(size, size / 6))
    m = measure(filtered)
    table = rp.metrics_table({"baseline": m["antes"], "baseline + filtro": m["depois"]})
    return filtered, table


# ----------------------------------------------------------------------------- 12. uma viagem
def trip_ids(root: Path = rp.ROOT) -> dict[str, list[str]]:
    """Os `id` das viagens de treino, teste e validação, por ordem alfabética, segundo o manifesto."""
    manifest = pd.read_csv(Path(root) / rp.MANIFEST, dtype=str)
    return {SPLIT_NAMES[s]: sorted(manifest.loc[manifest["split"] == s, "id"]) for s in ("train", "test", "validation")}


def plot_trip(trip_id: str, bases: dict, models: dict, root: Path = rp.ROOT,
              size: int = FILTER_SIZE) -> tuple[bytes, pd.DataFrame]:
    """Real, baseline, J0, J50 e baseline + filtro de uma viagem; devolve a imagem e a exatidão de cada linha."""
    manifest = pd.read_csv(Path(root) / rp.MANIFEST, dtype=str)
    found = manifest.loc[manifest["id"] == trip_id, "split"]
    if found.empty:
        raise ValueError(f"A viagem {trip_id!r} não existe; ver trip_ids().")
    split = found.iloc[0]
    df = bases[split][bases[split]["id"] == trip_id]
    rows = {name: rp.predict_points(models, name, df) for name in rp.MODELS}
    filtered = apply_filter(order_points(rows["baseline"]), THRESHOLD, gaussian_kernel(size, size / 6))
    trip = filtered[["target", "predicted", "predicted_filtrado"]].rename(columns={
        "target": "real", "predicted": "baseline", "predicted_filtrado": "baseline + filtro"})
    for name in ("J0", "J50"):
        trip[name] = order_points(rows[name])["predicted"].to_numpy()
    order = ("baseline", "J0", "J50", "baseline + filtro")
    y = trip["real"].to_numpy()
    accuracy = pd.DataFrame({name: {"exatidão": round(class_metrics(y, trip[name].to_numpy())["accuracy"], 4)}
                             for name in order}).T
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "viagem.png"
        draw_trip(trip, order, f"{trip_id} ({SPLIT_NAMES[split]})", path)
        return path.read_bytes(), accuracy
