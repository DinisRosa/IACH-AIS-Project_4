# Segmentação de viagens AIS em pesca e navegação

Dada uma viagem de um navio de pesca registada por AIS, classificar **cada ponto** como **pesca** ou **navegação**, com uma rede neuronal convolucional unidimensional (CNN 1D). Compara-se a rede sobre a viagem completa com a mesma rede sobre janelas, e mede-se o efeito de um filtro temporal sobre as previsões.

## O que está na entrega

| O quê | Onde |
|---|---|
| **Relatório** | [`latex/relatorio_pt.pdf`](latex/relatorio_pt.pdf) (fonte: `latex/relatorio_pt.tex`) |
| **Reproduzir os resultados** | [`reproducao.ipynb`](reproducao.ipynb) (já vem executado, com as saídas) |
| **Previsões viagem a viagem** | [`viagens/README.md`](viagens/README.md) ou em [PDF](viagens/galeria_viagens.pdf) |
| Código e testes | [`src/ais/`](src/ais/), [`tests/`](tests/) |
| Modelos treinados (congelados) | [`modelos/`](modelos/) |
| Proposta entregue no início | [`latex/proposta_IAHC_DINIS_ROSA.pdf`](latex/proposta_IAHC_DINIS_ROSA.pdf) |

## Reproduzir os resultados

Precisa de Python 3.12 ou mais recente (testado com 3.14.4, em Linux, só CPU). A partir da pasta do projeto:

```bash
python3 -m venv iach-ais-venv-4
```

```bash
iach-ais-venv-4/bin/python -m pip install -r requirements.txt
```

```bash
iach-ais-venv-4/bin/jupyter lab reproducao.ipynb
```

No Windows, trocar `iach-ais-venv-4/bin/` por `iach-ais-venv-4\Scripts\`. No Jupyter, escolher **Run → Run All Cells**.

- O notebook descarrega o conjunto de dados do Zenodo (cerca de 170 MB) para `data/`, se ainda não existir, e confirma o MD5.
- Aplica os três modelos de `modelos/` e compara **15 551 valores** (por conjunto, viagem e segmento) e os principais números do relatório com os das execuções originais. Na máquina do autor coincidem todos e a execução demora cerca de um minuto, sem contar com a descarga.
- A última secção, desligada por omissão (`REPETIR_TREINO`), treina de novo os modelos e compara os pesos.
- Noutro processador ou sistema operativo não há garantia de números idênticos; o notebook mostra onde diferem.

O notebook não repete a escolha da época (precisava dos 300 modelos intermédios de cada treino), nem as curvas de perda e os tempos de treino.

## Resultados em resumo

| Modelo ou variante | Conjunto | Exatidão por ponto | Nota |
|---|---|---|---|
| Baseline (viagem completa) | teste | 94,7 % | otimista: o teste serviu para escolher |
| J0 (janelas de 64 sem sobreposição) | teste | 93,4 % | otimista |
| J50 (janelas de 64 com 50 %) | teste | 93,7 % | otimista; fragmenta menos |
| Baseline, medição final | validação | 94,4 % | classe maioritária: 83,2 % |
| Baseline com filtro de 301 pontos | validação | 94,8 % | **não é uma medição independente** |

As janelas não superam a viagem completa (RQ1). O filtro reduz muito a fragmentação: os segmentos de pesca previstos passam de 486 para 32, com 18 reais (RQ2). A interação entre sobreposição e filtro (RQ3) ficou sem resposta.

**Papéis dos conjuntos**, trocados face ao habitual: o `test` serve para **selecionar** e o `validation` para a **medição final**. A divisão é por viagem, pelo que não se afirma generalização a navios nunca vistos.

## Dados

Song Wu, *Detailed Labelled Fishing Trajectories from AIS*, Zenodo, [10.5281/zenodo.7283281](https://doi.org/10.5281/zenodo.7283281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): 123 viagens e 1 026 279 pontos (o nome do ficheiro e a página dizem 128). Os dados não estão neste repositório. Divisão 70/15/15 por viagem, seed 42, em [`manifests/split_manifest_seed42.csv`](manifests/split_manifest_seed42.csv).

## Estrutura

| Pasta ou ficheiro | O que é |
|---|---|
| `reproducao.ipynb` | Repete e confere os resultados |
| `src/ais/` | Pacote `ais`: `phase1/` (biblioteca), `cli/` (programas), `reproduce.py` (funções do notebook) |
| `tests/` | Testes com dados sintéticos (um lê 3 viagens de treino) |
| `modelos/` | Os três modelos congelados e os valores de referência |
| `configs/` | Configurações de treino, protocolos de seleção e autorizações de acesso (`authorizations/`) |
| `manifests/` | Divisão por viagem |
| `latex/` | Relatório, figuras e números gerados por código, modelo IJCAI e proposta inicial |
| `viagens/` | Galeria gerada por código: uma imagem por viagem de teste e de validação |
| `docs/` | `00` decisões, modelos, protocolos e referências verificadas; `01` dados e preparação |
| `processo/` | Como o projeto foi conduzido: registos e estudo do trabalho com agentes de IA |
| `AGENTS.md`, `CLAUDE.md` | Regras seguidas pelos agentes de IA que ajudaram no projeto |
| `data/`, `results/` | Criados localmente; não versionados |

### A pasta `processo/`

| Ficheiro | O que é |
|---|---|
| [`PROGRESS.md`](processo/PROGRESS.md) | Estado, decisões, pendências e registo das sessões |
| [`REVISION_LOG.md`](processo/REVISION_LOG.md) | Revisões dos documentos, com ID e cor |
| [`handoff.md`](processo/handoff.md) | Ponto de situação para retomar o trabalho |
| [`guia_desenvolvimento/`](processo/guia_desenvolvimento/guia_desenvolvimento.pdf) | O que é e para que serve cada pasta e ficheiro |
| [`investigacao_agentes/`](processo/investigacao_agentes/comparacao_workflows.pdf) | Comparação dos fluxos de trabalho com agentes em quatro tentativas, com um kit de arranque |

## Testes

Depois da instalação acima:

```bash
iach-ais-venv-4/bin/python -m pytest tests/
```

## Programas (`src/ais/cli/`)

Para correr um programa, instalar primeiro o pacote (uma vez):

```bash
iach-ais-venv-4/bin/python -m pip install -e . --no-deps
```

Depois, a partir da raiz, `iach-ais-venv-4/bin/python -m ais.cli.<nome>`. São o registo de como os resultados foram produzidos: a maioria precisa de `data/` e `results/` da máquina do autor. Para conferir resultados, usar o notebook. Os marcados **não repetir** abriram ou mediram um conjunto reservado.

| Programa | O que faz |
|---|---|
| `create_split_manifest` | Cria o manifesto de divisão por viagem (seed 42, 70/15/15). Não refazer. |
| `verify_trip_count` | Confirma as 123 viagens e o manifesto. |
| `check_units_train` | Verifica unidades e convenções no treino. |
| `build_clean_dataset --split train\|validation\|test` | Constrói a base limpa de cada conjunto. |
| `count_anomalies_train` | Conta saltos e inversões de rumo no treino. |
| `run_phase1_training <config>` | Treina a CNN sobre a viagem completa. |
| `select_on_test` | Escolhe época e limiar da baseline no `test`. **Não repetir.** |
| `freeze_baseline` | Congela a baseline escolhida. |
| `build_final_results` | Macros `resultados.tex` e figuras `final_*.png` (estas não entram no relatório). |
| `run_window_training <config>` | Treina a CNN sobre janelas. |
| `select_windows_on_test` | Escolhe J0 e J50 no `test`. **Não repetir.** |
| `build_window_results [--report-figures-only]` | Macros `resultados_janelas.tex` e figuras `janelas_*`; com a opção, só as três figuras do relatório (exige a autorização `test_report_figures_baseline` e regista o acesso). |
| `final_validation` | Medição final no `validation`. **Não repetir.** |
| `build_validation_results [--worst-trip-figure-only]` | Macros e figuras da medição final, a partir de resultados guardados; com a opção, só a linha temporal da Figura 7 (exige autorização e regista a leitura). |
| `analyze_error_runs --split test\|train` | Blocos de erro (o `test` exige autorização). |
| `eval_postproc_test` | Efeito de várias janelas no `test` (exige autorização). |
| `postproc_validation --version <protocolo>` | Filtro sobre as previsões guardadas do `validation`. **Não repetir.** |
| `build_postproc_results` | Macros e figuras do filtro, a partir de resultados guardados; `--first-version-only` e `--results-figure-only` geram só uma parte. |
| `verify_postproc_independent [--size N] <csv>` | Segunda implementação das métricas do filtro. |
| `build_trip_gallery` | Galeria `viagens/` a partir das previsões guardadas (exige autorizações e regista as leituras). Depois, `build_trip_gallery_pdf`. |
| `build_trip_gallery_pdf` | A galeria em LaTeX e PDF; precisa de `pdflatex`. |
| `build_window_analysis_macros` | Macros dos blocos de erro (`resultados_buracos.tex`). |
| `plot_postprocessing_kernel` | Figura da janela gaussiana, com dados sintéticos. |
| `plot_trip_diagnostic <viagem>` | Diagnóstico de uma viagem do `test` (exige autorização). |
| `segment_metrics <previsões.csv>` | Métricas por segmento. |
| `count_shared_vessels` | Navios partilhados entre conjuntos (só o manifesto). |
| `export_reference` | Copia os modelos congelados para `modelos/` e grava os valores de referência do notebook, a partir de `results/`. |

## Compilar o relatório

A partir de `latex/`:

```bash
pdflatex -interaction=nonstopmode -output-directory=build relatorio_pt.tex
```

```bash
(cd build && BIBINPUTS=..: BSTINPUTS=..: bibtex relatorio_pt)
```

Depois, repetir o primeiro comando pelo menos três vezes, até o `.aux` deixar de mudar: com menos passagens, alguns números de linha aparecem entre as colunas. O PDF fica em `latex/build/`; o da raiz de `latex/` é uma cópia da versão entregue. Os números do relatório vêm das macros em `latex/generated/`, que não se editam à mão. O Anexo B liga a `viagens/galeria_viagens.pdf` no ramo `main`: não mover esse ficheiro.

## Versões anteriores (etiquetas git)

| Etiqueta | O que guarda |
|---|---|
| `antes-da-entrega` | O repositório antes desta arrumação (com os ficheiros retirados) |
| `proposta-pt-v1` | A proposta em LaTeX, antes de ser substituída pelo relatório |
| `docs-historico-v1` | Os documentos de fase já concluídos (`docs/02` a `docs/06`) |

Para ler um ficheiro guardado, por exemplo:

```bash
git show docs-historico-v1:docs/04_pos_processamento.md
```
