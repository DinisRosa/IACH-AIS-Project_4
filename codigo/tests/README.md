# Testes (`codigo/tests/`)

Os testes estão divididos nas mesmas pastas que o código em [`codigo/src/ais/`](../src/ais/): cada teste fica na pasta do código que testa. Quase todos usam dados sintéticos, inventados dentro do próprio teste; um (`cnn_comum/test_access_policy.py`) lê três viagens reais do treino e é saltado se `data/` ainda não existir.

```bash
iach-ais-venv-4/bin/python -m pytest codigo/tests/
```

O pytest procura também dentro das subpastas. Para correr só uma parte, por exemplo: `pytest codigo/tests/pos_processamento/`.

| Pasta | Ficheiro | O que testa |
|---|---|---|
| [`divisao_dados/`](divisao_dados/) | `test_count_shared_vessels.py` | Contagem de navios com viagens em mais de um conjunto |
| [`limpeza_dados/`](limpeza_dados/) | `test_build_clean_dataset.py` | Recálculo do tempo, distância, velocidade, rumo e variação de rumo dentro de cada viagem |
| | `test_count_anomalies_train.py` | Contagem de saltos e inversões de rumo |
| [`cnn_comum/`](cnn_comum/) | `test_sequences.py` | Sequências por viagem, normalizador, validação, separação interna e carregamento |
| | `test_point_alignment.py` | Correspondência 1:1 entre pontos, tempos, entradas e rótulos |
| | `test_access_policy.py` | `load_training_data` só aceita o treino coerente com o manifesto |
| | `test_model_shapes.py` | Forma da saída, campo recetivo e número de parâmetros da CNN |
| | `test_loss_and_gradients.py` | Perda, gradientes, otimizador, teste rápido de treino e avaliação |
| | `test_checkpoint_and_training_loop.py` | Checkpoints, configuração, métricas e ciclo de treino com paragem |
| | `test_integration.py` | Integração de ponta a ponta: dados → sequências → normalizador → CNN → passo de treino |
| [`modelo_baseline/`](modelo_baseline/) | `test_final_results_format.py` | Formatação dos números que vão para o LaTeX |
| [`modelo_janelas/`](modelo_janelas/) | `test_windows.py` | Janelas, cobertura, lotes com máscara, perda mascarada e reconstrução por média |
| | `test_select_windows.py` | Escolha de J0 e J50 no `test` (uma só abertura) |
| [`avaliacao/`](avaliacao/) | `test_segments_and_metrics.py` | Extração de segmentos e métricas por segmento |
| | `test_reserved_access.py` | Acesso ao `test` e ao `validation`, regras de escolha da época e do limiar, escolha e congelamento da baseline |
| | `test_reserved_diagnostic.py` | Leitura de diagnóstico de uma viagem reservada |
| [`medicao_final/`](medicao_final/) | `test_final_validation.py` | Medição única no `validation` |
| | `test_validation_figure_authorization.py` | A figura da validação recusa uma autorização inválida |
| [`pos_processamento/`](pos_processamento/) | `test_postprocessing.py` | Janela gaussiana e suavização das probabilidades |
| | `test_postproc_validation.py` | Aplicação do filtro às previsões do `validation` e medição antes e depois |
| | `test_postproc_first_version_macros.py` | Macros da primeira versão do filtro |
| | `test_window_analysis_macros.py` | Macros da análise dos blocos de erro |
| [`galeria_viagens/`](galeria_viagens/) | `test_trip_gallery.py` | Geração da galeria de viagens |
| | `test_trip_gallery_pdf.py` | Conversão da página da galeria para LaTeX |
| [`reproducao/`](reproducao/) | `test_reproduce.py` | Funções de `reproducao.ipynb` |
| | `test_pipeline.py` | Funções de `codigo/src/pipeline.ipynb` |

As pastas não têm `__init__.py`: o pytest dispensa-o porque todos os ficheiros têm nomes diferentes. Antes de serem divididos em pastas, os testes estavam todos em `tests/` (hoje `codigo/tests/`), e `cnn_comum/test_integration.py` chamava-se `test_integration_phase1.py`; essa versão está na etiqueta git `antes-reorganizacao-tests`.
