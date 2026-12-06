"""Prepara o que `reproducao.ipynb` precisa para conferir os resultados (REV-088).

Corre-se uma vez, na máquina onde estão os resultados originais (`results/`, não versionados):
  - copia os três modelos congelados para `codigo/modelos/` (com época, limiar e hash em `codigo/modelos/modelos.json`);
  - junta em `codigo/modelos/resultados_de_referencia.json` os valores que as execuções ORIGINAIS gravaram.
Só lê ficheiros de resultados já gravados: não abre dados, não corre a CNN e não recalcula nada, para a
comparação do notebook ser com as execuções que deram origem ao relatório.

Execução (a partir da raiz do projeto):
    iach-ais-venv-4/bin/python -m ais.reproducao.export_reference
"""
from __future__ import annotations

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

from ais.avaliacao.reserved import sha256_of

ROOT = Path(__file__).resolve().parents[4]
FROZEN = {"baseline": ("results/baseline_frozen", "baseline"),
          "J0": ("results/windows_j0_frozen", "j0"),
          "J50": ("results/windows_j50_frozen", "j50")}
POINT_KEYS = ("global", "matriz_confusao_linhas_real_colunas_previsto", "por_viagem")
RUN_META = ("fonte", "fonte_sha256", "criado_utc", "split")


def _json(root: Path, relative: str) -> dict:
    """Lê o ficheiro JSON `relative`, relativo a `root`, e devolve o seu conteúdo."""
    return json.loads((root / relative).read_text(encoding="utf-8"))


def _write(path: Path, content: dict) -> None:
    """Escreve `content` em `path` como JSON legível, em UTF-8, com uma mudança de linha no fim."""
    path.write_text(json.dumps(content, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def export_models(root: Path = ROOT) -> dict:
    """Copia os checkpoints congelados para `codigo/modelos/`, confirmando o hash de cada um."""
    out = root / "codigo" / "modelos"
    out.mkdir(exist_ok=True)
    models = {}
    for name, (folder, label) in FROZEN.items():
        frozen = _json(root, f"{folder}/{label}_frozen.json")
        source = root / folder / frozen["checkpoint"]
        if sha256_of(source) != frozen["checkpoint_sha256"]:
            raise ValueError(f"{name}: o checkpoint congelado não confere com o seu manifesto.")
        shutil.copyfile(source, out / f"{label}.pt")
        models[name] = {"ficheiro": f"{label}.pt", "sha256": frozen["checkpoint_sha256"],
                        "epoca": frozen["epoca"], "limiar": frozen["limiar"],
                        "congelado_utc": frozen["congelado_utc"]}
    _write(out / "modelos.json", models)
    return models


def collect_reference(root: Path = ROOT) -> dict:
    """Os valores das execuções originais, organizados como os devolve `ais.reproducao.reproduce`."""
    base = _json(root, "results/baseline_frozen/final_results.json")
    windows = _json(root, "results/windows_final/final_results_windows.json")
    final = _json(root, "results/final_validation/final_validation.json")
    base_test = _json(root, "results/baseline_frozen/test_segment_results.json")
    selection = {"baseline": _json(root, "results/phase1_select/selection_test.json"),
                 "J0": _json(root, "results/windows_j0/selection_test.json"),
                 "J50": _json(root, "results/windows_j50/selection_test.json")}

    data = {}
    for split in ("train", "validation", "test"):
        d = _json(root, f"results/clean_{split}/summary.json")["diagnostics"]
        data[split] = {k: d[k] for k in ("linhas", "viagens", "target_contagem",
                                         "comparacao_com_colunas_originais")}

    def point(tables: dict) -> dict:
        """Seleciona de `tables` só as chaves das métricas por ponto (`POINT_KEYS`)."""
        return {k: tables[k] for k in POINT_KEYS}

    train = {"baseline": point(base["resultados_treino_baseline"])}
    test = {"baseline": {"ponto": point(base_test["metricas_no_test"]), "segmento": base_test["metricas_por_segmento"]}}
    thresholds = {}
    for name, sel in selection.items():
        chosen = sel["epoca_escolhida"]
        thresholds[name] = {"limiar": sel["limiar_escolhido"], "grelha": sel["grelha_de_limiares"],
                            "perda_no_teste": sel["curva_de_perda_por_epoca"][str(chosen)]}
        if name != "baseline":
            train[name] = point(windows["variantes"][name]["treino"])
            test[name] = {"ponto": point(sel["metricas_no_test_com_limiar_escolhido"]),
                          "segmento": sel["metricas_por_segmento"]}

    filtered = {}
    for size, folder in (("13", "results/postproc_validation"), ("301", "results/postproc_validation_v2")):
        r = _json(root, f"{folder}/postproc_validation.json")
        filtered[size] = {
            when: {"ponto": point(r[when]["ponto"]), "segmento": r[when]["segmento"]}
            for when in ("antes", "depois")} | {"mudancas": r["mudancas"]}

    test_filter = _json(root, "results/postproc_window_analysis/test_eval.json")
    errors = {split: {k: v for k, v in _json(root, f"results/postproc_window_analysis/{split}.json").items()
                      if k not in RUN_META} for split in ("test", "train")}

    return {
        "dados": data,
        "anomalias_treino": base["dados"]["anomalias_treino"],
        "modelo": {k: base["modelo"][k] for k in ("parametros", "campo_recetivo", "canais_de_entrada")},
        "treino": train,
        "teste": test,
        "limiares": thresholds,
        "validacao": {"ponto": point(final["validation"]), "segmento": final["segmentos_validation"]},
        "filtro_validacao": filtered,
        "filtro_teste": {k: test_filter[k] for k in ("resumo", "exatidao_por_viagem", "mudancas")},
        "erros": errors,
    }


def main() -> None:
    """Atualiza `codigo/modelos/`: copia os modelos congelados e grava os resultados de referência."""
    export_models()
    reference = collect_reference()
    reference = {"meta": {"criado_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                          "comando": "iach-ais-venv-4/bin/python -m ais.reproducao.export_reference",
                          "origem": "ficheiros de results/ das execuções originais"}, **reference}
    _write(ROOT / "codigo" / "modelos" / "resultados_de_referencia.json", reference)
    print("codigo/modelos/ atualizada: 3 modelos, modelos.json e resultados_de_referencia.json")


if __name__ == "__main__":
    main()
