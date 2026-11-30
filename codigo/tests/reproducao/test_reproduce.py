"""Testes das funções de `reproducao.ipynb` (REV-088), com dados sintéticos e os ficheiros de `codigo/modelos/`."""
import json
import shutil
from pathlib import Path

import pytest

from ais.reproducao import reproduce as rp
from ais.avaliacao.reserved import read_log

ROOT = Path(__file__).resolve().parents[3]


def _authorize(root: Path, **changes) -> None:
    auth = {"id": "a1", "finalidade": "reproducao", "conjuntos_autorizados": ["test", "validation"],
            "validation_autorizado": True} | changes
    path = root / rp.AUTH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(auth), encoding="utf-8")


def test_reserved_read_needs_authorization(tmp_path):
    with pytest.raises(PermissionError):
        rp.check_reserved_access("test", tmp_path)
    assert not (tmp_path / "results").exists()


@pytest.mark.parametrize("changes", [{"finalidade": "selecao"}, {"conjuntos_autorizados": ["test"]},
                                     {"validation_autorizado": False}])
def test_validation_refused_when_authorization_does_not_cover_it(tmp_path, changes):
    _authorize(tmp_path, **changes)
    with pytest.raises(PermissionError):
        rp.check_reserved_access("validation", tmp_path)


def test_authorized_read_is_logged_and_train_needs_nothing(tmp_path):
    rp.check_reserved_access("train", tmp_path)
    _authorize(tmp_path)
    rp.check_reserved_access("validation", tmp_path)
    events = read_log(tmp_path / "results" / "access_log.jsonl")
    assert [(e["event"], e["split"]) for e in events] == [("reproducao_read", "validation")]


def test_wrong_dataset_is_rejected_and_kept(tmp_path):
    path = tmp_path / rp.CSV_PATH
    path.parent.mkdir(parents=True)
    path.write_text("outro ficheiro", encoding="utf-8")
    with pytest.raises(ValueError):
        rp.get_dataset(tmp_path)
    assert path.read_text(encoding="utf-8") == "outro ficheiro"


def test_missing_dataset_is_downloaded_into_new_data_folder(tmp_path):
    source = tmp_path / "fonte.csv"
    source.write_text("id,x\n1,2\n", encoding="utf-8")
    root = tmp_path / "projeto"  # sem data/
    path = rp.get_dataset(root, url=source.as_uri(), md5=rp.md5_of(source))
    assert path == root / rp.CSV_PATH and path.read_text(encoding="utf-8") == "id,x\n1,2\n"
    assert not path.with_name(path.name + ".part").exists()
    assert rp.get_dataset(root, url="file:///nao/existe", md5=rp.md5_of(source)) == path  # já existe: não descarrega


def test_failed_download_explains_and_leaves_nothing(tmp_path):
    with pytest.raises(RuntimeError, match="descarregar à mão"):
        rp.get_dataset(tmp_path, url=(tmp_path / "nao_existe.csv").as_uri(), md5="0")
    assert not any((tmp_path / "data").iterdir())


def test_delivered_models_load_and_a_changed_file_is_rejected(tmp_path):
    assert set(rp.load_models(ROOT)) == set(rp.MODELS)
    shutil.copytree(ROOT / "codigo" / "modelos", tmp_path / "codigo" / "modelos")
    with open(tmp_path / "codigo" / "modelos" / "j0.pt", "ab") as f:
        f.write(b"x")
    with pytest.raises(ValueError):
        rp.load_models(tmp_path)


def test_compare_counts_values_and_reports_differences():
    expected = {"n": 3, "x": 0.5, "rows": [{"a": "p"}], "nan": float("nan")}
    assert rp.compare(expected, {"n": 3, "x": 0.5 + 1e-9, "rows": [{"a": "p"}], "nan": float("nan")}) == (4, [])
    n, bad = rp.compare(expected, {"n": 4, "x": 0.6, "rows": []})
    assert n == 4 and len(bad) == 4


def test_report_macros_include_the_headline_numbers():
    macros = rp.report_macros(ROOT)
    assert macros["resVaValidAcc"].startswith("94,")
