# Código do projeto (`codigo/src/ais/`)

O pacote `ais` está dividido numa pasta por parte do trabalho, pela ordem em que as partes se fizeram. Cada pasta tem um `README.md` com o que faz cada ficheiro. Dentro dos ficheiros, cada função e classe tem uma *docstring* em português (o texto entre `"""` logo a seguir ao `def` ou à `class`) que diz o que faz, o que recebe e devolve e, quando ajuda, onde é usada e porquê.

| # | Pasta | Parte do trabalho |
|---|---|---|
| 1 | [`divisao_dados/`](divisao_dados/) | Divisão das viagens em treino, teste e validação (70/15/15, seed 42) e verificações dos IDs |
| 2 | [`limpeza_dados/`](limpeza_dados/) | Base limpa (características por ponto) e verificações feitas só no treino |
| 3 | [`cnn_comum/`](cnn_comum/) | O que a baseline e as janelas partilham: preparação das sequências, a CNN 1D, o treino e a inferência |
| 4 | [`modelo_baseline/`](modelo_baseline/) | A CNN sobre a viagem completa: treino, escolha da época e do limiar, congelamento e resultados |
| 5 | [`modelo_janelas/`](modelo_janelas/) | A CNN sobre janelas de 64 pontos, J0 e J50 (o mesmo código; só muda a configuração) |
| 6 | [`avaliacao/`](avaliacao/) | Métricas por ponto e por segmento, critérios de seleção e acesso controlado ao `test` e ao `validation` |
| 7 | [`medicao_final/`](medicao_final/) | A medição única no `validation` e os seus números e figuras |
| 8 | [`pos_processamento/`](pos_processamento/) | O filtro temporal sobre as probabilidades, a escolha da janela e os seus resultados |
| 9 | [`galeria_viagens/`](galeria_viagens/) | As imagens viagem a viagem (`viagens/`) e o PDF da galeria |
| 10 | [`reproducao/`](reproducao/) | As funções dos notebooks `codigo/src/pipeline.ipynb` (o projeto passo a passo) e `reproducao.ipynb` (conferência), e a exportação dos modelos congelados |

## Como correr um programa

Os ficheiros que são programas correm-se a partir da raiz do projeto com o nome da pasta e do ficheiro, sem `.py`:

```bash
iach-ais-venv-4/bin/python -m ais.limpeza_dados.build_clean_dataset --split train
```

Os programas são o registo de como os resultados foram produzidos: a maioria precisa de `data/` e `results/`, que só existem localmente, no meu computador. Para conferir os resultados, usar o notebook `reproducao.ipynb`. Os marcados **não repetir** nos `README.md` das pastas abriram ou mediram um conjunto reservado.

Os outros ficheiros são biblioteca: não se correm, são importados pelos programas, pelos testes e pelo notebook (por exemplo, `from ais.cnn_comum.model import build_cnn`).

## Nomes antigos

Antes de ser dividido em pastas, o código estava em `src/ais/phase1/` (biblioteca), `src/ais/cli/` (programas) e `src/ais/reproduce.py`. Os ficheiros gerados antes dessa divisão (cabeçalhos de `documentacao/latex/relatorio/generated/`, `viagens/proveniencia.json`, `codigo/configs/*protocol*.json`, `codigo/modelos/resultados_de_referencia.json`) registam o comando com o nome antigo. O código das funções não mudou, só o lugar. A versão anterior está na etiqueta git `antes-reorganizacao-src`.

Mais tarde, `src/` passou para dentro de `codigo/` (com `tests/`, `configs/`, `manifests/` e `modelos/`); os ficheiros gerados antes registam os caminhos sem `codigo/`. A versão anterior está na etiqueta `antes-reorganizacao-pastas`.

| Nome antigo (`ais.…`) | Nome novo (`ais.…`) |
|---|---|
| `cli.create_split_manifest` | `divisao_dados.create_split_manifest` |
| `cli.verify_trip_count` | `divisao_dados.verify_trip_count` |
| `cli.count_shared_vessels` | `divisao_dados.count_shared_vessels` |
| `cli.build_clean_dataset` | `limpeza_dados.build_clean_dataset` |
| `cli.check_units_train` | `limpeza_dados.check_units_train` |
| `cli.count_anomalies_train` | `limpeza_dados.count_anomalies_train` |
| `phase1.data` | `cnn_comum.data` |
| `phase1.model` | `cnn_comum.model` |
| `phase1.training` | `cnn_comum.training` |
| `phase1.inference` | `cnn_comum.inference` |
| `phase1.artifacts` | `cnn_comum.artifacts` |
| `phase1.config` | `cnn_comum.config` |
| `phase1.utils` | `cnn_comum.utils` |
| `phase1.checks` | `cnn_comum.checks` |
| `cli.run_phase1_training` | `modelo_baseline.train_baseline` |
| `cli.select_on_test` | `modelo_baseline.select_on_test` |
| `cli.freeze_baseline` | `modelo_baseline.freeze_baseline` |
| `cli.build_final_results` | `modelo_baseline.build_final_results` |
| `phase1.windows` | `modelo_janelas.windows` |
| `cli.run_window_training` | `modelo_janelas.train_windows` |
| `cli.select_windows_on_test` | `modelo_janelas.select_windows_on_test` |
| `cli.build_window_results` | `modelo_janelas.build_window_results` |
| `phase1.metrics` | `avaliacao.metrics` |
| `phase1.segments` | `avaliacao.segments` |
| `cli.segment_metrics` | `avaliacao.segment_metrics` |
| `phase1.selection` | `avaliacao.selection` |
| `phase1.reserved` | `avaliacao.reserved` |
| `cli.final_validation` | `medicao_final.final_validation` |
| `cli.build_validation_results` | `medicao_final.build_validation_results` |
| `phase1.postprocessing` | `pos_processamento.postprocessing` |
| `cli.analyze_error_runs` | `pos_processamento.analyze_error_runs` |
| `cli.eval_postproc_test` | `pos_processamento.eval_postproc_test` |
| `cli.postproc_validation` | `pos_processamento.postproc_validation` |
| `cli.verify_postproc_independent` | `pos_processamento.verify_postproc_independent` |
| `cli.build_window_analysis_macros` | `pos_processamento.build_window_analysis_macros` |
| `cli.build_postproc_results` | `pos_processamento.build_postproc_results` |
| `cli.plot_postprocessing_kernel` | `pos_processamento.plot_postprocessing_kernel` |
| `cli.build_trip_gallery` | `galeria_viagens.build_trip_gallery` |
| `cli.build_trip_gallery_pdf` | `galeria_viagens.build_trip_gallery_pdf` |
| `cli.plot_trip_diagnostic` | `galeria_viagens.plot_trip_diagnostic` |
| `reproduce` | `reproducao.reproduce` |
| `cli.export_reference` | `reproducao.export_reference` |
