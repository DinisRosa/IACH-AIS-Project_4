"""Funções do notebook `reproducao.ipynb`: repetir os resultados do relatório e conferi-los (REV-088).

Parte do CSV público (Zenodo) e dos três modelos congelados em `codigo/modelos/`; usa as mesmas funções das
execuções originais (preparação, previsão, métricas, filtro) e compara o que sai com
`codigo/modelos/resultados_de_referencia.json`, gravado a partir dessas execuções (`ais.reproducao.export_reference`).
Nada aqui escolhe nem ajusta o que quer que seja.

Conjuntos reservados: ler o `test` ou o `validation` exige a autorização
`codigo/configs/authorizations/reproducao.json` (finalidade "reproducao") e cada leitura fica registada em
`results/access_log.jsonl`.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import tempfile
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from ais.limpeza_dados import build_clean_dataset as clean
from ais.pos_processamento.analyze_error_runs import analyze, coverage_table
from ais.modelo_baseline.build_final_results import pct, pt, thousands
from ais.limpeza_dados.count_anomalies_train import count_per_trip, summary as anomaly_summary
from ais.divisao_dados.create_split_manifest import assign_splits, read_ids_and_row_counts, validate
from ais.pos_processamento.eval_postproc_test import evaluate as evaluate_test_filter
from ais.medicao_final.final_validation import apply_frozen
from ais.pos_processamento.postproc_validation import THRESHOLD, apply_filter, measure, order_points
from ais.modelo_janelas.select_windows_on_test import segment_report
from ais.cnn_comum.artifacts import load_checkpoint
from ais.cnn_comum.data import (
    INPUT_CHANNELS, N_INPUT_CHANNELS, apply_scaler, build_full_sequences, build_sequence_loader,
    fit_scaler, validate_training_data,
)
from ais.cnn_comum.inference import tables_for
from ais.cnn_comum.model import build_cnn, count_parameters, receptive_field
from ais.pos_processamento.postprocessing import gaussian_kernel
from ais.avaliacao.reserved import RESERVED, log_access, sha256_of
from ais.avaliacao.selection import choose_threshold
from ais.cnn_comum.training import build_loss, build_optimizer, evaluate_training_subset, train_model
from ais.cnn_comum.utils import set_reproducibility
from ais.modelo_janelas.windows import (
    WindowSet, predict_window_probabilities, reconstructed_loss_per_point, train_window_epoch,
)

ROOT = Path(__file__).resolve().parents[4]
ZENODO_URL = "https://zenodo.org/records/7283281/files/128_fishing_trajs.csv?download=1"
CSV_MD5 = "c5953081f511e228b19e46ca85fe304f"  # o publicado pelo Zenodo para 128_fishing_trajs.csv
CSV_PATH = "data/123_fishing_trajs.csv"
MANIFEST = "codigo/manifests/split_manifest_seed42.csv"
AUTH = "codigo/configs/authorizations/reproducao.json"
MODELS = ("baseline", "J0", "J50")
DEVICE = torch.device("cpu")


def _json(path: Path) -> dict:
    """Lê um ficheiro JSON (codificado em UTF-8) e devolve o seu conteúdo."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ----------------------------------------------------------------------------- 1. dados
def md5_of(path: Path) -> str:
    """O MD5 do ficheiro, calculado por blocos de 1 MiB para não o carregar todo para memória."""
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def get_dataset(root: Path = ROOT, url: str = ZENODO_URL, md5: str = CSV_MD5) -> Path:
    """Devolve o CSV original, descarregando-o do Zenodo (cerca de 170 MB) se ainda não existir.

    Confirma sempre o MD5; um ficheiro diferente não é usado nem substituído.
    """
    path = Path(root) / CSV_PATH
    if path.exists():
        print(f"CSV encontrado em {CSV_PATH}; não é preciso descarregar.")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)  # cria data/ se não existir
        part = path.with_name(path.name + ".part")
        print(f"{CSV_PATH} não existe: a descarregar do Zenodo (cerca de 170 MB, só na primeira vez)...")
        shown = set()

        def progress(blocks: int, block_size: int, total: int) -> None:
            """Mostra a percentagem da descarga de 20 em 20 por cento, sem repetir valores."""
            if total > 0:
                step = min(100, blocks * block_size * 100 // total) // 20 * 20
                if step not in shown:
                    shown.add(step)
                    print(f"  {step} %")

        try:
            urllib.request.urlretrieve(url, part, reporthook=progress)
        except OSError as error:
            part.unlink(missing_ok=True)
            raise RuntimeError(
                f"A descarga falhou ({error}). Confirmar a ligação à Internet e correr de novo, ou "
                f"descarregar à mão {url} e gravá-lo como {path}.") from error
        if md5_of(part) != md5:
            raise ValueError(f"O ficheiro descarregado não é o esperado (MD5); ficou em {part}.")
        part.rename(path)
        print(f"Descarregado para {CSV_PATH}.")
    if md5_of(path) != md5:
        raise ValueError(f"{path} não é o ficheiro do Zenodo (MD5 diferente).")
    return path


def check_split(csv_path: Path, root: Path = ROOT) -> dict:
    """Refaz a divisão por viagem (seed 42), lendo só a coluna `id`, e exige que seja a do manifesto."""
    counts, total = read_ids_and_row_counts(Path(csv_path))
    assignment = assign_splits(list(counts))
    manifest = pd.read_csv(Path(root) / MANIFEST, dtype=str)
    if assignment != dict(zip(manifest["id"], manifest["split"])):
        raise ValueError("A divisão refeita não é igual à de codigo/manifests/split_manifest_seed42.csv.")
    return validate(assignment, counts, total)


def check_reserved_access(split: str, root: Path = ROOT, auth: str = AUTH) -> None:
    """Para o `test` e o `validation`: exige uma autorização de reprodução e regista a leitura.

    `auth` é o ficheiro da autorização (relativo à raiz): o de `reproducao.ipynb` por omissão; o
    `pipeline.ipynb` usa o seu (`codigo/configs/authorizations/pipeline.json`), com as mesmas condições.
    """
    if split not in RESERVED:
        return
    root = Path(root)
    auth_path = root / auth
    if not auth_path.is_file():
        raise PermissionError(f"Sem autorização para ler '{split}': falta {auth}.")
    auth_data = _json(auth_path)
    if (auth_data.get("finalidade") != "reproducao" or split not in auth_data.get("conjuntos_autorizados", [])
            or (split == "validation" and not auth_data.get("validation_autorizado"))):
        raise PermissionError(f"A autorização em {auth} não cobre a leitura de '{split}'.")
    auth = auth_data
    log_access(root / "results" / "access_log.jsonl",
               {"event": "reproducao_read", "split": split, "authorization": auth["id"]})


def prepare_split(split: str, csv_path: Path, root: Path = ROOT, auth: str = AUTH) -> tuple[pd.DataFrame, dict]:
    """Base limpa de um conjunto, construída em memória a partir do CSV, e o seu resumo."""
    if split not in clean.SPLITS:
        raise ValueError(f"Conjunto desconhecido: {split!r}")
    check_reserved_access(split, root, auth)
    ids = clean.load_split_ids(Path(root) / MANIFEST, split)
    raw = clean.load_raw(Path(csv_path), ids)
    df = clean.build(raw, split)
    if set(df["id"].unique()) != ids:
        raise ValueError(f"Faltam viagens do manifesto no conjunto {split}.")
    validate_training_data(df)  # estrutura, ordem e ausentes esperados
    d = clean.diagnostics(df, raw)
    return df, {k: d[k] for k in ("linhas", "viagens", "target_contagem", "comparacao_com_colunas_originais")}


def training_anomalies(train_df: pd.DataFrame, threshold_kn: float = 30.0) -> dict:
    """Resume as anomalias de velocidade do treino: viagens com pontos acima de `threshold_kn` nós."""
    return anomaly_summary(count_per_trip(train_df, threshold_kn), threshold_kn)


# ----------------------------------------------------------------------------- 2. modelos e previsões
def load_models(root: Path = ROOT) -> dict:
    """Os três modelos congelados, depois de confirmar o SHA-256 de cada ficheiro."""
    folder = Path(root) / "codigo" / "modelos"
    models = {}
    for name, meta in _json(folder / "modelos.json").items():
        path = folder / meta["ficheiro"]
        if sha256_of(path) != meta["sha256"]:
            raise ValueError(f"{name}: {path} não é o modelo congelado (SHA-256 diferente).")
        model, checkpoint = load_checkpoint(path, DEVICE)
        models[name] = {**meta, "caminho": path, "modelo": model, "checkpoint": checkpoint}
    return models


def model_description() -> dict:
    """Descreve a rede: número de parâmetros, campo recetivo e canais de entrada."""
    return {"parametros": count_parameters(build_cnn(n_channels=N_INPUT_CHANNELS)),
            "campo_recetivo": receptive_field(), "canais_de_entrada": list(INPUT_CHANNELS)}


def predict_points(models: dict, name: str, df: pd.DataFrame) -> pd.DataFrame:
    """Uma probabilidade e uma classe por ponto, com a época e o limiar congelados do modelo."""
    m = models[name]
    pred, _ = apply_frozen(name, m["caminho"], m["limiar"], build_full_sequences(df),
                           df[["point_id", "label"]], DEVICE)
    return pred


def evaluate_models(models: dict, df: pd.DataFrame, names=MODELS) -> tuple[dict, dict]:
    """Previsões e métricas (por ponto e por segmento) de cada modelo pedido."""
    predictions = {name: predict_points(models, name, df) for name in names}
    metrics = {name: {"ponto": tables_for(p), "segmento": segment_report(p)} for name, p in predictions.items()}
    return predictions, metrics


def thresholds_on_test(models: dict, test_df: pd.DataFrame, predictions: dict) -> dict:
    """Repete, para a época congelada de cada modelo, a perda no teste e a escolha do limiar.

    A escolha da época precisava dos 300 modelos de cada treino, que não estão no repositório.
    """
    out = {}
    for name, pred in predictions.items():
        m = models[name]
        seqs = [apply_scaler(s, m["checkpoint"]["scaler"]) for s in build_full_sequences(test_df)]
        if name == "baseline":
            loader = build_sequence_loader(seqs, shuffle=False, seed=0)
            loss = evaluate_training_subset(m["modelo"], loader, build_loss(), DEVICE, 0.5)["mean_loss_per_point"]
        else:
            cfg = m["checkpoint"]["config"]
            ws = WindowSet(seqs, cfg["window_length"], cfg["overlap"])
            prob, _ = predict_window_probabilities(m["modelo"], ws, DEVICE)
            loss = reconstructed_loss_per_point(prob, ws.y[0])
        threshold, grid = choose_threshold(pred["p_fishing"].to_numpy(), pred["target"].to_numpy())
        out[name] = {"limiar": threshold, "grelha": grid, "perda_no_teste": float(loss)}
    return out


# ----------------------------------------------------------------------------- 3. filtro e erros
def _as_saved(pred: pd.DataFrame) -> pd.DataFrame:
    """As execuções originais filtraram previsões lidas de CSV: passa pelo mesmo formato, em memória."""
    from io import StringIO

    return order_points(pd.read_csv(StringIO(pred.to_csv(index=False)), dtype={"id": str}))


def filter_effect(pred: pd.DataFrame, size: int) -> dict:
    """Métricas antes e depois do filtro gaussiano (sigma = tamanho/6, limiar 0,65) sobre a baseline."""
    filtered = apply_filter(_as_saved(pred), THRESHOLD, gaussian_kernel(size, size / 6))
    return measure(filtered)


def filter_windows_on_test(pred: pd.DataFrame) -> dict:
    """O efeito das janelas de 13, 201, 301 e 401 pontos no teste, a partir das previsões `pred`."""
    return evaluate_test_filter(_as_saved(pred))


def error_blocks(pred: pd.DataFrame) -> dict:
    """Blocos de pontos consecutivos mal classificados e o que cada janela do filtro conseguiria remover."""
    result, runs = analyze(_as_saved(pred))
    result["janelas_candidatas"] = coverage_table(runs)
    return result


# ----------------------------------------------------------------------------- 4. treino (opcional)
def train_like_frozen(name: str, models: dict, train_df: pd.DataFrame, log=lambda m: None):
    """Treina de novo um modelo, com a configuração e a seed do congelado, até à época congelada.

    Só usa o treino. Devolve (modelo, scaler, configuração, épocas).
    """
    frozen = models[name]
    epochs = frozen["epoca"]
    cfg = dict(frozen["checkpoint"]["config"])
    set_reproducibility(cfg["seed"], deterministic=True)
    sequences = build_full_sequences(train_df)
    scaler = fit_scaler(sequences)
    sequences = [apply_scaler(s, scaler) for s in sequences]
    torch.manual_seed(cfg["seed"])
    model = build_cnn(n_channels=N_INPUT_CHANNELS).to(DEVICE)
    if name == "baseline":
        cfg.update(max_epochs=epochs, patience=epochs, time_budget_seconds=float("inf"),
                   checkpoint_every_epoch=True)
        with tempfile.TemporaryDirectory() as tmp:
            train_model(model, sequences, [], cfg, DEVICE, scaler, INPUT_CHANNELS,
                        checkpoint_path=Path(tmp) / "best.pt", log=log)
            model, _ = load_checkpoint(Path(tmp) / "checkpoints" / f"epoch_{epochs:03d}.pt", DEVICE)
    else:
        ws = WindowSet(sequences, cfg["window_length"], cfg["overlap"])
        optimizer = build_optimizer(model, {"lr": cfg["lr"]})
        for epoch in range(1, epochs + 1):
            r = train_window_epoch(model, ws, optimizer, cfg["batch_size"], cfg["seed"] + epoch, DEVICE)
            log(f"{name} época {epoch}: perda {r['mean_loss_per_occurrence']:.4f}")
    return model, scaler, cfg, epochs


def retrain(name: str, models: dict, train_df: pd.DataFrame, log=lambda m: None) -> dict:
    """Treina de novo um modelo até à época congelada e compara os pesos com os do repositório.

    Só usa o treino.
    """
    model, _, _, epochs = train_like_frozen(name, models, train_df, log)
    new, old = model.state_dict(), models[name]["modelo"].state_dict()
    diff = max(float((new[k] - old[k]).abs().max()) for k in old)
    return {"modelo": name, "epocas": epochs, "pesos_identicos": all(torch.equal(new[k], old[k]) for k in old),
            "maior_diferenca": diff}


# ----------------------------------------------------------------------------- 5. conferência
def to_plain(value):
    """Passa a tipos JSON (como os ficheiros de referência): chaves em texto, números nativos."""
    def default(o):
        """Converte valores NumPy em tipos nativos do Python para o `json.dumps`; outros tipos dão erro."""
        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
        raise TypeError(f"Tipo não convertível: {type(o).__name__}")

    return json.loads(json.dumps(value, default=default))


def load_reference(root: Path = ROOT) -> dict:
    """Lê os resultados de referência guardados em `codigo/modelos/` para comparar com os obtidos."""
    return _json(Path(root) / "codigo" / "modelos" / "resultados_de_referencia.json")


def compare(expected, obtained, tolerance: float = 1e-6, path: str = "") -> tuple[int, list[str]]:
    """Compara valor a valor tudo o que está em `expected`; devolve (n.º de valores, diferenças).

    Inteiros e texto têm de ser iguais; números decimais podem diferir até `tolerance` (relativa ou absoluta).
    """
    if isinstance(expected, dict):
        if not isinstance(obtained, dict):
            return 1, [f"{path}: esperava um grupo de valores"]
        n, bad = 0, []
        for key, value in expected.items():
            if key not in obtained:
                n, bad = n + 1, bad + [f"{path}/{key}: em falta"]
                continue
            m, b = compare(value, obtained[key], tolerance, f"{path}/{key}")
            n, bad = n + m, bad + b
        return n, bad
    if isinstance(expected, list):
        if not isinstance(obtained, list) or len(obtained) != len(expected):
            return 1, [f"{path}: listas de tamanho diferente"]
        n, bad = 0, []
        for i, (a, b_) in enumerate(zip(expected, obtained)):
            m, b = compare(a, b_, tolerance, f"{path}[{i}]")
            n, bad = n + m, bad + b
        return n, bad
    if isinstance(expected, float) and isinstance(obtained, (int, float)):
        same = (math.isclose(expected, obtained, rel_tol=tolerance, abs_tol=tolerance)
                or (math.isnan(expected) and math.isnan(obtained)))
    else:
        same = expected == obtained
    return 1, [] if same else [f"{path}: referência {expected!r}, obtido {obtained!r}"]


def check(results: dict, key: str, reference: dict) -> str:
    """Compara `results[key]` com a referência e devolve uma frase; guarda para o resumo final."""
    n, bad = compare(reference[key], to_plain(results[key]))
    if bad:
        return f"{key}: {len(bad)} de {n} valores DIFERENTES, por exemplo:\n  " + "\n  ".join(bad[:5])
    return f"{key}: {n} valores iguais aos originais"


def final_check(results: dict, reference: dict) -> pd.DataFrame:
    """Uma linha por grupo da referência: quantos valores se compararam e quantos diferem."""
    rows = []
    for key, expected in reference.items():
        if key == "meta":
            continue
        if key not in results:
            rows.append({"grupo": key, "valores": 0, "diferentes": None, "estado": "não calculado"})
            continue
        n, bad = compare(expected, to_plain(results[key]))
        rows.append({"grupo": key, "valores": n, "diferentes": len(bad),
                     "estado": "igual" if not bad else "DIFERENTE"})
    return pd.DataFrame(rows)


def report_macros(root: Path = ROOT) -> dict:
    """Os números que o relatório usa, lidos das macros geradas em `documentacao/latex/relatorio/generated/`."""
    macros = {}
    for path in sorted((Path(root) / "documentacao" / "latex" / "relatorio" / "generated").glob("*.tex")):
        for line in path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\\newcommand\{\\(res\w+)\}\{(.*)\}\s*$", line)
            if m:
                macros[m.group(1)] = m.group(2)
    return macros


def report_table(results: dict, root: Path = ROOT) -> pd.DataFrame:
    """Os principais números do relatório ao lado dos reproduzidos, com a mesma formatação."""
    macros = report_macros(root)
    base_test = results["teste"]["baseline"]
    val, f301, f13 = results["validacao"], results["filtro_validacao"]["301"], results["filtro_validacao"]["13"]

    def acc(t):
        """A exatidão por ponto, global, de uma tabela de métricas, já formatada em percentagem."""
        return pct(t["ponto"]["global"]["accuracy"])

    rows = [
        ("Dados: pontos no total", "resDadosLinhas",
         thousands(sum(d["linhas"] for d in results["dados"].values()))),
        ("Baseline no treino: exatidão", "resTreinoAcc", pct(results["treino"]["baseline"]["global"]["accuracy"])),
        ("Baseline no teste: exatidão", "resTesteAcc", acc(base_test)),
        ("Validação: exatidão da baseline", "resVaValidAcc", acc(val)),
        ("Validação: classe maioritária", "resVaValidAccMaj", pct(val["ponto"]["global"]["accuracy_maioritaria"])),
        ("Validação: F1 de pesca", "resVaValidPescaF", pt(val["ponto"]["global"]["por_classe"]["pesca"]["f1"], 3)),
        ("Validação: F1 de navegação", "resVaValidNavF",
         pt(val["ponto"]["global"]["por_classe"]["navegação"]["f1"], 3)),
        ("Validação: segmentos de pesca reais", "resVaSegPescaNRef", str(val["segmento"]["pesca"]["n_ref_segments"])),
        ("Validação: segmentos de pesca previstos", "resVaSegPescaNPred",
         str(val["segmento"]["pesca"]["n_pred_segments"])),
        ("Filtro de 13 pontos: exatidão", "resPpViDepoisAcc", pct(f13["depois"]["ponto"]["global"]["accuracy"])),
        ("Filtro de 301 pontos: exatidão", "resPpDepoisAcc", acc(f301["depois"])),
        ("Filtro de 301 pontos: erros", "resPpDepoisErros",
         thousands(f301["depois"]["ponto"]["global"]["n_errors"])),
        ("Filtro de 301 pontos: segmentos de pesca previstos", "resPpDSegPescaNPred",
         str(f301["depois"]["segmento"]["pesca"]["n_pred_segments"])),
    ]
    out = []
    for label, macro, value in rows:
        if macro not in macros:
            raise KeyError(f"A macro \\{macro} não existe em documentacao/latex/relatorio/generated/.")
        clean_text = lambda s: s.replace("\\,\\%", " %").replace("\\,", " ")
        out.append({"valor": label, "no relatório": clean_text(macros[macro]), "reproduzido": clean_text(value),
                    "igual": macros[macro] == value})
    return pd.DataFrame(out)


def metrics_table(metrics: dict) -> pd.DataFrame:
    """Resumo legível: exatidão, F1 por classe e segmentos de pesca, uma linha por modelo ou variante."""
    rows = {}
    for name, m in metrics.items():
        g = m["ponto"]["global"]
        fishing = m["segmento"]["pesca"]
        rows[name] = {"exatidão": round(g["accuracy"], 4), "erros": g["n_errors"],
                      "F1 pesca": round(g["por_classe"]["pesca"]["f1"], 3),
                      "F1 navegação": round(g["por_classe"]["navegação"]["f1"], 3),
                      "segmentos de pesca previstos": fishing["n_pred_segments"],
                      "segmentos de pesca reais": fishing["n_ref_segments"],
                      "F1 de segmentos de pesca": round(fishing["f1"], 3)}
    return pd.DataFrame.from_dict(rows, orient="index")
