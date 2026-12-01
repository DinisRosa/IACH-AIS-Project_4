"""A opção que refaz a linha temporal da Figura 8 recusa uma autorização inválida, sem ler nada (só sintéticos)."""
import json

import pytest

from ais.pos_processamento import build_postproc_results as P


def test_invalid_authorization_stops_before_reading(tmp_path, monkeypatch):
    auth = tmp_path / P.FIG_AUTH
    auth.parent.mkdir(parents=True)
    auth.write_text(json.dumps({"id": "x", "conjuntos_autorizados": ["test"], "finalidade": "figuras_relatorio",
                                "validation_autorizado": False}), encoding="utf-8")
    monkeypatch.setattr(P, "ROOT", tmp_path)
    monkeypatch.setattr(P, "PP", tmp_path / "nao-existe")
    with pytest.raises(PermissionError):
        P.main(["--trip-figure-only"])
    assert not (tmp_path / "results").exists()


def test_figure_labels_match_report_names():
    assert (P.BEFORE, P.AFTER) == ("baseline", "baseline + pós-processamento")
