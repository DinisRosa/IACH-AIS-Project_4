"""A galeria de viagens em LaTeX e PDF (REV-077), a partir da página `viagens/README.md`.

Converte a página gerada por `build_trip_gallery` (mesmos textos, tabelas e imagens) e compila-a. Não lê
previsões, resultados nem dados: só a página e as imagens já versionadas. Conhece apenas o formato dessa
página; uma construção que não reconheça pára a conversão, para nada se perder em silêncio.

Desde a REV-101 o PDF segue o modelo IJCAI--ECAI 26, como o relatório, e o texto fica num ficheiro à parte,
lido tanto pelo PDF da galeria como pelo Anexo C do relatório. Desde a REV-103 cada viagem (título, imagem
e tabela) ocupa uma coluna do texto, com a imagem à largura da coluna. Escreve:
  - viagens/galeria_corpo.tex (o texto; quem o lê define `\\galdir`, o caminho de `viagens/`)
  - viagens/galeria_viagens.tex e viagens/galeria_viagens.pdf (o PDF separado)

Execução (a partir da raiz do projeto, depois de `build_trip_gallery`; precisa de `pdflatex`):
    iach-ais-venv-4/bin/python -m ais.galeria_viagens.build_trip_gallery_pdf
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FOLDER = ROOT / "viagens"
NAME = "galeria_viagens"
BODY = "galeria_corpo"
ANCHOR = "gal-"  # prefixo das âncoras, para não chocarem com as do relatório
NEW_PAGE = {"Teste": "teste", "Validação": "validacao"}  # secções com âncora (para a lista de conjuntos)
BACK = "[Voltar ao topo]"

GENERATED = "% Gerado por ais.galeria_viagens.build_trip_gallery_pdf a partir de viagens/README.md. NÃO EDITAR À MÃO."
PREAMBLE = GENERATED + r"""
% PDF separado da galeria, no modelo IJCAI--ECAI 26 (REV-101); o texto está em galeria_corpo.tex, que também é o
% Anexo C do relatório. Compilar a partir de viagens/.
\documentclass{article}
\pdfpagewidth=8.5in
\pdfpageheight=11in
\usepackage{../documentacao/latex/relatorio/FormattingGuidelines-IJCAI-ECAI-26/ijcai26}
\usepackage{times}
\usepackage[hidelinks]{hyperref}
\usepackage[utf8]{inputenc}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{tabularx}
\newcommand{\galdir}{}
% Sem padrões de hifenização portugueses: não partir palavras.
\hyphenpenalty=10000
\exhyphenpenalty=10000
\emergencystretch=3em
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
"""
AUTHOR = "\n".join([r"    Dinis Soveral Botelho Rosa", r"    \affiliations", r"    Universidade de Coimbra, Departamento de Engenharia Informática",
                    r"    \emails", r"    uc2024278343@student.uc.pt"])


def escape(text: str) -> str:
    r"""Protege em LaTeX os caracteres especiais (`& % # _ $`) e troca «·» por `\textperiodcentered{}`."""
    text = re.sub(r"([&%#_$])", r"\\\1", text)
    return text.replace(" \\%", "\\,\\%").replace("·", r"\textperiodcentered{}")


def inline(text: str) -> str:
    """Converte para LaTeX as ligações, o negrito, o itálico e o código de uma linha de Markdown."""
    out = []
    for i, part in enumerate(re.split(r"(\[[^\]]*\]\([^)]*\))", text)):
        if i % 2:
            label, url = re.fullmatch(r"\[([^\]]*)\]\(([^)]*)\)", part).groups()
            if url.startswith("#"):
                out.append(rf"\hyperlink{{{ANCHOR}{url[1:]}}}{{{inline(label)}}}")
            elif url.startswith("http"):
                out.append(rf"\href{{{url}}}{{{inline(label)}}}")
            else:  # ficheiro do repositório: no PDF fica só o texto
                out.append(inline(label))
            continue
        part = escape(part)
        # o código pode mudar de linha depois de cada «/» (caminhos longos numa coluna)
        part = re.sub(r"`([^`]*)`", lambda m: r"\texttt{" + m.group(1).replace("/", r"/\allowbreak{}") + "}", part)
        part = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", part)
        out.append(re.sub(r"\*([^*]+)\*", r"\\emph{\1}", part))
    return "".join(out)


def table(rows: list[str], fit: bool = False) -> list[str]:
    """Tabela Markdown em LaTeX. Com `fit`, as colunas de números partem o cabeçalho para caber na coluna."""
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    header, rule, body = cells[0], cells[1], cells[2:]
    spec = ["r" if r.endswith(":") else "l" for r in rule]
    for k in range(len(spec)):  # colunas com frases longas passam a parágrafo, até à largura da coluna
        if max(len(row[k]) for row in body) > 60:
            spec[k] = r">{\raggedright\arraybackslash}X"
        elif fit and spec[k] == "r":
            spec[k] = r">{\raggedleft\arraybackslash}X"
    line = lambda row: " & ".join(inline(c) for c in row) + r" \\"
    wide = any("X" in s for s in spec)
    begin = rf"\begin{{tabularx}}{{\linewidth}}{{{''.join(spec)}}}" if wide else rf"\begin{{tabular}}{{{''.join(spec)}}}"
    return [r"{\centering\small", begin, r"\toprule", line(header), r"\midrule",
            *[line(r) for r in body], r"\bottomrule", r"\end{tabularx}\par}" if wide else r"\end{tabular}\par}"]


def to_body(page: str) -> tuple[str, str]:
    """O título e o texto da galeria (sem preâmbulo), para o PDF separado e para o Anexo C do relatório."""
    lines, out, title, i, in_trip = page.split("\n"), [], None, 0, False
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.startswith(("<!--", '<a id="')):
            out.append("")
        elif line.startswith("# "):
            title = inline(line[2:])
        elif line.startswith("## "):
            name = line[3:]
            if name in NEW_PAGE:
                out.append(rf"\hypertarget{{{ANCHOR}{NEW_PAGE[name]}}}{{}}")
            out.append(rf"\section*{{{inline(name)}}}")
        elif line.startswith("### "):
            trip = line[4:]
            in_trip = True  # título, imagem e tabela ficam na mesma página
            out += [r"\par\smallskip\noindent\begin{minipage}{\linewidth}\setlength{\parskip}{3pt}",
                    rf"\hypertarget{{{ANCHOR}{trip}}}{{}}\textbf{{\large {inline(trip)}}}\par"]
        elif line.startswith(BACK):
            if not in_trip:
                raise ValueError("«Voltar ao topo» fora de uma viagem.")
            in_trip = False
            out += [r"\end{minipage}", r"\par"]
        elif m := re.fullmatch(r"!\[[^\]]*\]\(([^)]+)\)", line):
            out.append(rf"{{\centering\includegraphics[width=\linewidth]{{\galdir {m.group(1)}}}\par}}")
        elif line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            out += table(block, fit=in_trip)  # a tabela de cada viagem cabe na coluna
            continue
        elif line.startswith("- "):
            out.append(r"\begin{itemize}")
            while i < len(lines) and lines[i].startswith("- "):
                out.append(r"\item " + inline(lines[i][2:]))
                i += 1
            out.append(r"\end{itemize}")
            continue
        elif line.startswith(("<", ">", "```", "    ", "####")):
            raise ValueError(f"Construção não prevista na linha {i + 1}: {line[:60]}")
        else:
            # a lista de viagens não se justifica, para não abrir espaços largos, nem parte os IDs no hífen
            text = inline(line)
            out += [rf"{{\raggedright\exhyphenpenalty=10000 {text}\par}}\medskip" if line.startswith("Viagens:")
                    else text, ""]
        i += 1
    if title is None or in_trip:
        raise ValueError("A página não tem título ou tem uma viagem por fechar.")
    body = re.sub(r"\n{3,}", "\n\n", "\n".join([GENERATED, "% Texto da galeria, lido por galeria_viagens.tex e pelo Anexo C "
                                               "do relatório; \\galdir é o caminho de viagens/.", *out, ""]))
    return title, body


def to_latex(title: str) -> str:
    """O PDF separado da galeria: o preâmbulo IJCAI, o título e o texto de galeria_corpo.tex."""
    return "\n".join([PREAMBLE, rf"\title{{{title}}}", "", r"\author{", AUTHOR, "}", "", r"\begin{document}",
                      r"\maketitle", "", rf"\input{{{BODY}}}", "", r"\end{document}", ""])


def compile_pdf(folder: Path) -> Path:
    """Compila o `.tex` da galeria com `pdflatex` (duas passagens) e copia o PDF para `folder`.

    Levanta `RuntimeError` com o fim do registo se o `pdflatex` falhar.
    """
    command = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error"]
    with tempfile.TemporaryDirectory() as tmp:
        for _ in range(2):  # a segunda passagem resolve as ligações internas
            run = subprocess.run([*command, f"-output-directory={tmp}", f"{NAME}.tex"], cwd=folder,
                                 capture_output=True, text=True, errors="replace")
            if run.returncode != 0:
                raise RuntimeError("O pdflatex falhou:\n" + run.stdout[-2000:])
        return Path(shutil.copy(Path(tmp) / f"{NAME}.pdf", folder / f"{NAME}.pdf"))


def main() -> None:
    """Converte `viagens/README.md` em LaTeX, escreve os dois `.tex` e compila o PDF."""
    title, body = to_body((FOLDER / "README.md").read_text(encoding="utf-8"))
    (FOLDER / f"{BODY}.tex").write_text(body, encoding="utf-8")
    (FOLDER / f"{NAME}.tex").write_text(to_latex(title), encoding="utf-8")
    print(f"escritos viagens/{BODY}.tex, viagens/{NAME}.tex e {compile_pdf(FOLDER).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
