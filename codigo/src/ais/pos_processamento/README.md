# 8. Pós-processamento: o filtro temporal (`pos_processamento/`)

Uma média gaussiana das probabilidades vizinhas, dentro de cada viagem, que tira os blocos curtos de erro. Aplica-se só à baseline, sobre as probabilidades já guardadas (não volta a correr a CNN). Inclui a análise que escolheu o tamanho da janela (301 pontos).

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `postprocessing.py` | biblioteca | O filtro: janela gaussiana (σ = tamanho/6) e suavização das probabilidades, sem atravessar viagens. |
| `analyze_error_runs.py` | programa | Mede o comprimento dos blocos de erro da baseline, para escolher a janela (`--split train\|test`; o `test` exige autorização). |
| `build_window_analysis_macros.py` | programa | Macros dessa análise (`resultados_buracos.tex`). |
| `eval_postproc_test.py` | programa | Efeito de várias janelas no `test` (exige autorização). |
| `postproc_validation.py` | programa | Aplica o filtro às previsões guardadas do `validation` (`--version <protocolo>`). **Não repetir.** |
| `verify_postproc_independent.py` | programa | Segunda implementação, independente, das métricas do filtro, para confirmar os números. |
| `build_postproc_results.py` | programa | Macros e figuras do filtro; `--first-version-only` e `--results-figure-only` geram só uma parte; `--trip-figure-only` refaz só a linha temporal da Figura 8, a partir das previsões guardadas da validação, com a autorização `validation_report_figure_postproc.json` e registo da leitura. |
| `plot_postprocessing_kernel.py` | programa | Figura da janela gaussiana, com dados sintéticos. |
