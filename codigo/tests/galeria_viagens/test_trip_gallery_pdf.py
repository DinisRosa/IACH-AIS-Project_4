"""Conversão da página da galeria para LaTeX (ais.galeria_viagens.build_trip_gallery_pdf), só com dados sintéticos."""
import pytest

from ais.galeria_viagens.build_trip_gallery import BASE, PP, SETS, markdown
from ais.galeria_viagens.build_trip_gallery_pdf import BODY, to_body, to_latex


def _page() -> str:
    data = {}
    for split, trips in (("test", ("111-1", "222-2")), ("validation", ("333-3",))):
        values = {row: {t: {"accuracy": 0.5 + n / 10, "n_pred": 7, "n_ref": 2} for n, t in enumerate(trips)}
                  for row in SETS[split]["rows"]}
        data[split] = {"values": values, "points": {t: 1234 for t in trips}}
    return markdown(data)


def test_every_trip_image_and_value_reaches_the_latex():
    _, tex = to_body(_page())
    for path in ("teste/111-1.png", "teste/222-2.png", "validacao/333-3.png"):
        assert rf"\includegraphics[width=\linewidth]{{\galdir {path}}}" in tex
    assert tex.count(r"\begin{minipage}") == tex.count(r"\end{minipage}") == 3
    assert r"J0 & 60,0\,\% & 7 \\" in tex and f"{BASE} & 50,0\\,\\% & 7" in tex and PP in tex
    assert r"\hyperlink{gal-222-2}{222-2}" in tex and r"\hypertarget{gal-validacao}{}" in tex
    assert "](" not in tex and "**" not in tex and "Voltar ao topo" not in tex


def test_body_has_no_preamble_and_trips_stay_in_the_columns():
    _, tex = to_body(_page())
    assert r"\documentclass" not in tex and r"\begin{document}" not in tex and r"\maketitle" not in tex
    assert r"\onecolumn" not in tex and r"\clearpage" not in tex
    # a legenda (frases longas) e a tabela de cada uma das três viagens cabem na largura de uma coluna
    assert tex.count(r"\begin{tabularx}{\linewidth}") == tex.count(r"\end{tabularx}") == 4
    assert tex.count(r"{l>{\raggedleft\arraybackslash}X>{\raggedleft\arraybackslash}X}") == 3


def test_standalone_uses_ijcai_and_reads_the_body():
    title, _ = to_body(_page())
    tex = to_latex(title)
    assert "ijcai26" in tex and r"\newcommand{\galdir}{}" in tex and rf"\input{{{BODY}}}" in tex
    assert rf"\title{{{title}}}" in tex and r"\affiliations" in tex


def test_unknown_construction_is_refused():
    with pytest.raises(ValueError, match="não prevista"):
        to_body("# T\n\n> uma citação\n")
