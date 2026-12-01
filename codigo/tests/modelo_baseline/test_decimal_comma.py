"""As figuras do relatório escrevem os números dos eixos com vírgula decimal (REV-108; só sintéticos)."""
from ais.modelo_baseline.build_final_results import plt, pt, use_decimal_comma


def test_numeric_axis_uses_comma_and_text_axis_stays():
    fig, ax = plt.subplots()
    ax.plot([0.0, 0.5, 1.0], [0.0, 0.25, 0.8])
    ax.set_xticks([0, 1], ["pesca", "navegação"])
    use_decimal_comma(fig)
    fig.canvas.draw()
    y = [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
    x = [t.get_text() for t in ax.get_xticklabels()]
    plt.close(fig)
    assert any("," in v for v in y) and not any("." in v for v in y)
    assert x == ["pesca", "navegação"]


def test_pt_formats_with_comma():
    assert pt(50.1667, 1) == "50,2" and pt(0.65, 2) == "0,65"
