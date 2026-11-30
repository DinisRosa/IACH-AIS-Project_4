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

## Como o projeto funciona

1. **Dados:** cada linha do CSV é um ponto AIS de uma viagem, anotado como pesca ou navegação. As viagens são divididas em treino, teste e validação (70/15/15).
2. **Preparação:** para cada ponto calculam-se velocidade, variação de rumo e intervalo de tempo; junta-se a distância à costa. O normalizador ajusta-se só no treino.
3. **Modelo:** uma CNN 1D pequena devolve, para cada ponto, a probabilidade de pesca. Treina-se sobre a viagem completa (baseline) ou sobre janelas de 64 pontos (J0 e J50).
4. **Escolha:** a época e o limiar de decisão escolhem-se no teste; o modelo fica congelado e mede-se uma vez na validação.
5. **Filtro:** uma média gaussiana das probabilidades vizinhas reduz os blocos curtos de erro.

Cada pasta e ficheiro está explicado no [guia de desenvolvimento](processo/guia_desenvolvimento/guia_desenvolvimento.pdf); o método e a discussão, no [relatório](latex/relatorio_pt.pdf).

## Instalação

**É preciso:** Python 3.12 ou mais recente, ligação à Internet na primeira vez e cerca de 2 GB livres (o ambiente Python ocupa a maior parte; os dados, cerca de 170 MB). Não é preciso placa gráfica. Testado com Python 3.14.4 em Linux.

Obter o projeto (ou descarregar o ZIP na página do GitHub e extraí-lo):

```bash
git clone https://github.com/DinisRosa/IACH-AIS-Project_4.git
```

```bash
cd IACH-AIS-Project_4
```

Em **Linux ou macOS**, criar o ambiente e instalar as dependências:

```bash
python3 -m venv iach-ais-venv-4
```

```bash
iach-ais-venv-4/bin/python -m pip install -r requirements.txt
```

Em **Windows** (PowerShell ou linha de comandos):

```bat
py -m venv iach-ais-venv-4
```

```bat
iach-ais-venv-4\Scripts\python.exe -m pip install -r requirements.txt
```

Nos comandos seguintes, escritos para Linux e macOS, em Windows trocar `iach-ais-venv-4/bin/` por `iach-ais-venv-4\Scripts\`.

## Testar o projeto: correr o notebook

É a forma de confirmar que os resultados são os do relatório. A partir da pasta do projeto:

```bash
iach-ais-venv-4/bin/jupyter lab reproducao.ipynb
```

Abre-se o navegador. No menu, escolher **Run → Run All Cells** e esperar pela última secção.

**No VS Code** (com as extensões Python e Jupyter): abrir a pasta, abrir `reproducao.ipynb`, em **Select Kernel** escolher o ambiente `iach-ais-venv-4` e carregar em **Run All**.

**Sem abrir o Jupyter**, gerando uma cópia com as saídas em `results/reproducao.html`:

```bash
iach-ais-venv-4/bin/jupyter nbconvert --to html --execute --output-dir results reproducao.ipynb
```

### O que esperar

- Na primeira execução descarrega o conjunto de dados do Zenodo para `data/` e confirma o MD5. Depois, na máquina do autor, a execução demora cerca de um minuto.
- Cada secção termina com uma frase do tipo `teste: 2319 valores iguais aos originais`.
- **Correu bem** se a secção 11 terminar com:

```text
RESULTADOS REPRODUZIDOS: 15551 valores iguais aos originais e os 13 números do relatório coincidem.
```

- Se aparecer `HÁ DIFERENÇAS`, as linhas acima dizem em que valores. Noutro processador ou sistema operativo não há garantia de números idênticos: um ponto com probabilidade junto ao limiar pode mudar de classe.

| Secção do notebook | O que mostra |
|---|---|
| 1 a 3 | Dados (MD5), divisão por viagem e preparação |
| 4 e 5 | Modelos congelados e resultados no treino |
| 6 | Teste: baseline, J0 e J50 e a escolha do limiar (RQ1) |
| 7 | Validação: a medição final da baseline |
| 8 | Filtro temporal (RQ2) |
| 9 e 10 | Blocos de erro e uma viagem em imagem |
| 11 | **Conferência final** |
| 12 | Opcional: repetir o treino |

O notebook não repete a escolha da época (precisava dos 300 modelos intermédios de cada treino), nem as curvas de perda e os tempos de treino.

### Repetir o treino (opcional)

Na secção 12, mudar `REPETIR_TREINO = False` para `True` e correr de novo. Treina cada modelo até à sua época, só com o treino, e compara os pesos com os de `modelos/`. J0 e J50 demoram cerca de um minuto cada; a baseline (162 épocas), bastante mais (conte com 10 a 25 minutos). Para repetir só alguns, editar `MODELOS_A_REPETIR`.

## Testes automáticos

Verificam o código (não a qualidade do modelo), quase todos com dados inventados:

```bash
iach-ais-venv-4/bin/python -m pytest tests/
```

Esperado: `265 passed`. Antes de os dados existirem em `data/` (isto é, antes de correr o notebook), um teste é saltado.

## Usar os modelos em Python

Instalar o pacote no ambiente (uma vez):

```bash
iach-ais-venv-4/bin/python -m pip install -e . --no-deps
```

Exemplo: gravar o seguinte em `exemplo.py`, na pasta do projeto, para obter a previsão ponto a ponto de uma viagem de treino.

```python
from ais import reproduce as rp

modelos = rp.load_models()                       # os três modelos congelados
csv = rp.get_dataset()                           # descarrega o CSV, se faltar
treino, _ = rp.prepare_split("train", csv)       # base preparada
viagem = treino[treino["id"] == "211477000-3"]
previsoes = rp.predict_points(modelos, "baseline", viagem)   # ou "J0", "J50"
print(previsoes[["id", "t", "target", "p_fishing", "predicted"]].head())
```

```bash
iach-ais-venv-4/bin/python exemplo.py
```

`p_fishing` é a probabilidade de pesca, `predicted` a classe com o limiar do modelo (1 = pesca) e `target` a classe anotada. A preparação exige as colunas do conjunto de dados, incluindo o rótulo: o projeto avalia viagens anotadas e não inclui um programa para classificar ficheiros novos sem anotação.

## Problemas frequentes

| Sintoma | O que fazer |
|---|---|
| O `pip` não encontra uma versão (`No matching distribution`) | Confirmar a versão com `python3 --version`: tem de ser 3.12 ou mais recente |
| `python3 -m venv` falha em Debian ou Ubuntu | Instalar o pacote `python3-venv` do sistema |
| A descarga dos dados falha | Descarregar `128_fishing_trajs.csv` de [10.5281/zenodo.7283281](https://doi.org/10.5281/zenodo.7283281) e gravá-lo como `data/123_fishing_trajs.csv` |
| Erro de MD5 | O ficheiro em `data/` não é o do Zenodo ou ficou incompleto: apagá-lo e correr de novo |
| `Abrir o notebook a partir da pasta do projeto` | Iniciar o Jupyter na pasta que contém `src/` e `modelos/` |
| `ModuleNotFoundError` no notebook | O kernel não é o do ambiente `iach-ais-venv-4` |
| `PermissionError` ao ler `test` ou `validation` | Falta `configs/authorizations/reproducao.json` (vem no repositório) |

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

## Programas (`src/ais/cli/`)

Com o pacote instalado (ver acima), correm-se a partir da raiz com `iach-ais-venv-4/bin/python -m ais.cli.<nome>`. São o registo de como os resultados foram produzidos: a maioria precisa de `data/` e `results/` da máquina do autor. Para conferir resultados, usar o notebook. Os marcados **não repetir** abriram ou mediram um conjunto reservado.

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
