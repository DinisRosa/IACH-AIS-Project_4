"""Testes das funções de `codigo/src/pipeline.ipynb` (REV-094): dados sintéticos, o manifesto e `codigo/modelos/`."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from ais.avaliacao.reserved import read_log
from ais.reproducao import pipeline as pl
from ais.reproducao import reproduce as rp

ROOT = Path(__file__).resolve().parents[3]


def test_find_root_from_a_subfolder():
    assert pl.find_root(ROOT / "codigo" / "src" / "ais") == ROOT
    with pytest.raises(RuntimeError):
        pl.find_root(Path("/"))


def test_pipeline_authorization_is_separate_and_logged(tmp_path):
    with pytest.raises(PermissionError):
        rp.check_reserved_access("test", tmp_path, auth=pl.AUTH)
    path = tmp_path / pl.AUTH
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"id": "p1", "finalidade": "reproducao", "conjuntos_autorizados": ["test"],
                                "validation_autorizado": False}), encoding="utf-8")
    rp.check_reserved_access("test", tmp_path, auth=pl.AUTH)
    with pytest.raises(PermissionError):
        rp.check_reserved_access("validation", tmp_path, auth=pl.AUTH)
    with pytest.raises(PermissionError):  # a autorização do pipeline não serve à de reproducao.ipynb
        rp.check_reserved_access("test", tmp_path)
    events = read_log(tmp_path / "results" / "access_log.jsonl")
    assert [(e["split"], e["authorization"]) for e in events] == [("test", "p1")]


def test_real_pipeline_authorization_covers_only_reproduction():
    auth = json.loads((ROOT / pl.AUTH).read_text(encoding="utf-8"))
    assert auth["finalidade"] == "reproducao"
    assert set(auth["conjuntos_autorizados"]) == {"test", "validation"}


def test_cleaning_example_shows_one_trip_in_order():
    df = pd.DataFrame({"id": ["a"] * 3 + ["b"] * 2, "t": range(5), "x": 1.0, "y": 2.0,
                       "time_gap_calc_s": [np.nan, 1, 1, np.nan, 1], "distance_gap_calc_m": 0.0,
                       "speed_calc_mps": 0.0, "bearing_calc_deg": 0.0, "signed_turn_calc_deg": 0.0,
                       "distanceToShore": 5.0, "label": "01-sailing"})
    out = pl.cleaning_example(df, "b")
    assert len(out) == 2 and np.isnan(out["intervalo (s)"].iloc[0])


def test_trip_ids_match_the_manifest():
    ids = pl.trip_ids(ROOT)
    assert {k: len(v) for k, v in ids.items()} == {"treino": 87, "teste": 18, "validação": 18}


def test_train_step_without_training_keeps_the_frozen_model(capsys):
    models = rp.load_models(ROOT)
    before = models["J0"]["caminho"]
    pl.train_step("J0", models, pd.DataFrame(), train=False, root=ROOT)
    assert models["J0"]["caminho"] == before
    assert "NÃO corre aqui" in capsys.readouterr().out


def test_kernel_image_is_png():
    assert pl.plot_kernel(13)[:8] == b"\x89PNG\r\n\x1a\n"
