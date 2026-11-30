# 9. Galeria de viagens (`galeria_viagens/`)

As imagens viagem a viagem da pasta `viagens/` (real, baseline, J0, J50 e baseline com filtro) e o PDF da galeria.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `build_trip_gallery.py` | programa | Uma imagem por viagem do `test` e do `validation` e a página `viagens/README.md`, a partir das previsões guardadas (exige autorizações e regista as leituras). |
| `build_trip_gallery_pdf.py` | programa | Converte essa página em `viagens/galeria_corpo.tex` (o texto, também o Anexo C do relatório, o último) e `viagens/galeria_viagens.tex` e `.pdf` (o PDF separado, no modelo IJCAI; precisa de `pdflatex`). Correr depois do anterior. |
| `plot_trip_diagnostic.py` | programa | Gráfico de diagnóstico de uma viagem do `test`: `plot_trip_diagnostic <viagem>` (exige autorização). |
