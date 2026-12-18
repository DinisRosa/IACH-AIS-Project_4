# Segmentação de viagens AIS em pesca e navegação

Dada uma viagem de um navio de pesca registada por AIS, classificar **cada ponto** como **pesca** ou **navegação**, com uma rede neuronal convolucional unidimensional (CNN 1D). Compara-se a rede sobre a viagem completa com a mesma rede sobre janelas, e mede-se o efeito de um filtro temporal sobre as previsões.

## O que está na entrega

| O quê | Onde |
|---|---|
| **Relatório** | [`documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf`](documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf) (fonte: `documentacao/latex/relatorio/relatorio_pt.tex`). Os anexos trazem a comparação dos fluxos de trabalho com agentes (B), a galeria de viagens (C) e, no fim, o guia de desenvolvimento (D) |
| **Ver o projeto a correr, passo a passo** | [`codigo/src/pipeline.ipynb`](codigo/src/pipeline.ipynb) (já vem executado, com as saídas) |
| **Conferir os resultados do relatório** | [`reproducao.ipynb`](reproducao.ipynb) (já vem executado, com as saídas) |
| **Previsões viagem a viagem** | [`viagens/README.md`](viagens/README.md) ou em [PDF](viagens/galeria_viagens.pdf) |
| Código e testes | [`codigo/src/ais/`](codigo/src/ais/), [`codigo/tests/`](codigo/tests/) |
| Modelos treinados (congelados) | [`codigo/modelos/`](codigo/modelos/) |
| Proposta entregue no início | [`documentacao/latex/relatorio/proposta_IACH_DINIS_ROSA.pdf`](documentacao/latex/relatorio/proposta_IACH_DINIS_ROSA.pdf) |

## Como o projeto funciona

1. **Dados:** cada linha do CSV é um ponto AIS de uma viagem, anotado como pesca ou navegação. As viagens são divididas em treino, teste e validação (70/15/15).
2. **Preparação:** para cada ponto calculam-se velocidade, variação de rumo e intervalo de tempo; junta-se a distância à costa. O normalizador ajusta-se só no treino.
3. **Modelo:** uma CNN 1D pequena devolve, para cada ponto, a probabilidade de pesca. Treina-se sobre a viagem completa (baseline) ou sobre janelas de 64 pontos (J0 e J50).
4. **Escolha:** a época e o limiar de decisão escolhem-se no teste; o modelo fica congelado e mede-se uma vez na validação.
5. **Filtro:** uma média gaussiana das probabilidades vizinhas reduz os blocos curtos de erro.

Cada pasta e ficheiro está explicado no [guia de desenvolvimento](documentacao/latex/guia_desenvolvimento/guia_desenvolvimento.pdf); o método e a discussão, no [relatório](documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf).

## Instalação

**É preciso:** Python 3.12 ou mais recente, ligação à Internet na primeira vez e cerca de 2 GB livres (o ambiente Python ocupa a maior parte; os dados, cerca de 170 MB). Não é preciso placa gráfica.

**Sistema operativo:** o projeto foi desenvolvido e testado só em **Linux** (Python 3.14.4). **Não foi testado em Windows nem em macOS**: os comandos para Windows estão indicados abaixo, mas podem precisar de ajustes, e noutro sistema os números podem diferir ligeiramente (ver «O que esperar»).

Obter o projeto (ou descarregar o ZIP na página do GitHub e extraí-lo):

```bash
git clone https://github.com/DinisRosa/IACH-AIS-Project_4.git
cd IACH-AIS-Project_4
```

Em **Linux ou macOS**, criar o ambiente e instalar as dependências:

```bash
python3 -m venv iach-ais-venv-4
iach-ais-venv-4/bin/python -m pip install -r requirements.txt
```

Em **Windows** (PowerShell ou linha de comandos):

```bat
py -m venv iach-ais-venv-4
iach-ais-venv-4\Scripts\python.exe -m pip install -r requirements.txt
```

Nos comandos seguintes, escritos para Linux e macOS, em Windows trocar `iach-ais-venv-4/bin/` por `iach-ais-venv-4\Scripts\`.

## O que é preciso para correr

Não é preciso o repositório inteiro. O que está abaixo foi testado copiando só essas pastas para uma pasta vazia e correndo os notebooks até ao fim. `data/` (com o CSV, que se descarrega sozinho) e `results/` criam-se quando fazem falta.

| Para correr | Pastas e ficheiros obrigatórios |
|---|---|
| `codigo/src/pipeline.ipynb` | `codigo/src/` (o notebook e o pacote `ais/`), `codigo/manifests/`, `codigo/modelos/` e `codigo/configs/authorizations/pipeline.json` |
| `reproducao.ipynb` | `reproducao.ipynb`, `codigo/src/ais/`, `codigo/manifests/`, `codigo/modelos/`, `codigo/configs/authorizations/reproducao.json` e `documentacao/latex/relatorio/generated/` |
| Os programas da [linha de comandos](#correr-pela-linha-de-comandos) | `pyproject.toml` e a pasta `codigo/` inteira (as configurações de treino estão em `codigo/configs/`) |
| Instalar o ambiente | `requirements.txt` |

| Pasta | Porque é precisa |
|---|---|
| `codigo/src/ais/` | O código do projeto |
| `codigo/manifests/` | A divisão das viagens em treino, teste e validação; os notebooks confirmam que a refazem igual |
| `codigo/modelos/` | Os três modelos já treinados (baseline, J0 e J50) |
| `codigo/configs/authorizations/` | A autorização para ler o teste e a validação; sem ela, essa leitura é recusada |
| `documentacao/latex/relatorio/generated/` | Os números do relatório, que `reproducao.ipynb` confere um a um |

O resto (relatório, guia, galeria, registos) é documentação e não é preciso para correr.

## Ver o projeto a correr: o pipeline

O notebook [`codigo/src/pipeline.ipynb`](codigo/src/pipeline.ipynb) percorre o projeto pela ordem em que foi feito, chamando as funções de cada pasta de `codigo/src/ais/`. A partir da pasta do projeto:

```bash
iach-ais-venv-4/bin/jupyter lab codigo/src/pipeline.ipynb
```

No menu, **Run → Run All Cells**. Demora menos de um minuto (mais a descarga do CSV na primeira vez).

**Não é preciso descarregar os dados à mão.** Basta o repositório e o ambiente instalado (secção anterior): se `data/123_fishing_trajs.csv` já existir, é esse o usado; se não, o notebook cria `data/` e descarrega-o do Zenodo (cerca de 170 MB, sem conta nem registo) e confirma o MD5. As outras pastas locais (`results/`) também se criam sozinhas. O notebook encontra o código em `codigo/src/` sem ser preciso instalar o pacote. Usa-se o Zenodo, e não o Kaggle, porque é a fonte original e a API do Kaggle exige conta e uma chave.

| Passo | O que faz |
|---|---|
| 1 e 2 | Obtém o CSV (Zenodo), mostra os dados e divide as viagens em treino, teste e validação |
| 3 | Limpa os dados e recalcula tempo, distância, velocidade, rumo e variação de rumo |
| 4 | Prepara a entrada da CNN e mostra a rede |
| 5 a 7 | Treina a baseline, o J0 e o J50 (ver abaixo) |
| 8 e 9 | Compara os três no teste, escolhe o melhor e mede-o na validação |
| 10 | Cria a janela gaussiana e aplica o pós-processamento |
| 11 | Desenha uma viagem à escolha: real, baseline, J0, J50 e baseline + filtro |

- **Treino:** por omissão (`TREINAR = False`), os passos 5 a 7 mostram a função e o programa de treino, dizem que o treino não corre ali e usam os modelos já treinados de `codigo/modelos/`. Com `TREINAR = True` treinam de verdade, só com o treino (J0 e J50 cerca de um minuto cada; a baseline 10 a 25 minutos).
- **Viagem do gráfico:** mudar o ID em `VIAGEM` (a célula anterior lista os IDs de cada conjunto) e correr de novo essa célula.
- O teste e a validação são lidos com a autorização `codigo/configs/authorizations/pipeline.json`; cada leitura fica registada.
- **De onde vêm as funções:** `rp.…` são funções da reprodução do projeto, em [`codigo/src/ais/reproducao/reproduce.py`](codigo/src/ais/reproducao/reproduce.py), partilhadas com `reproducao.ipynb` (por exemplo `rp.get_dataset`, que obtém ou descarrega o CSV); `pl.…` são funções só do pipeline, em [`codigo/src/ais/reproducao/pipeline.py`](codigo/src/ais/reproducao/pipeline.py) (resumos e gráficos). Nenhuma delas é o método: chamam o código do projeto nas outras pastas de `codigo/src/ais/`. O notebook diz, em cada passo, que funções usa.

## Conferir os resultados: o notebook de reprodução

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

- Na primeira execução descarrega o conjunto de dados do Zenodo para `data/` e confirma o MD5. Depois, no meu computador, a execução demora cerca de um minuto.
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

Na secção 12, mudar `REPETIR_TREINO = False` para `True` e correr de novo. Treina cada modelo até à sua época, só com o treino, e compara os pesos com os de `codigo/modelos/`. J0 e J50 demoram cerca de um minuto cada; a baseline (162 épocas), bastante mais (conte com 10 a 25 minutos). Para repetir só alguns, editar `MODELOS_A_REPETIR`.

## Correr pela linha de comandos

Tudo pode correr-se sem abrir o Jupyter. Comandos para Linux e macOS, a partir da pasta do projeto; em Windows, trocar `iach-ais-venv-4/bin/` por `iach-ais-venv-4\Scripts\`.

**1. Instalar** (uma vez). O último comando instala o pacote `ais`, para os programas `python -m ais.…` funcionarem a partir da raiz:

```bash
git clone https://github.com/DinisRosa/IACH-AIS-Project_4.git
cd IACH-AIS-Project_4
python3 -m venv iach-ais-venv-4
iach-ais-venv-4/bin/python -m pip install -r requirements.txt
iach-ais-venv-4/bin/python -m pip install -e . --no-deps
```

**2. Os dois notebooks, sem abrir o Jupyter.** Descarregam o CSV se faltar e gravam o resultado, com todas as saídas, em `results/pipeline.html` e `results/reproducao.html`:

```bash
iach-ais-venv-4/bin/jupyter nbconvert --to html --execute --output-dir results codigo/src/pipeline.ipynb
iach-ais-venv-4/bin/jupyter nbconvert --to html --execute --output-dir results reproducao.ipynb
```

**3. Os testes:**

```bash
iach-ais-venv-4/bin/python -m pytest codigo/tests/
```

**4. O projeto passo a passo, com os programas** (só usam o treino). Cada um grava em `results/<nome>/` ou em `data/`:

```bash
# Dados: obter o CSV (descarrega-o se faltar) e confirmar as 123 viagens e o manifesto
iach-ais-venv-4/bin/python -c "from ais.reproducao import reproduce as rp; rp.get_dataset()"
iach-ais-venv-4/bin/python -m ais.divisao_dados.verify_trip_count
iach-ais-venv-4/bin/python -m ais.divisao_dados.count_shared_vessels
# Limpeza do treino e verificações (unidades, saltos e inversões de rumo)
iach-ais-venv-4/bin/python -m ais.limpeza_dados.build_clean_dataset --split train
iach-ais-venv-4/bin/python -m ais.limpeza_dados.check_units_train
iach-ais-venv-4/bin/python -m ais.limpeza_dados.count_anomalies_train
# Treino, 300 épocas cada (no meu computador: cerca de 19, 10 e 21 minutos)
iach-ais-venv-4/bin/python -m ais.modelo_baseline.train_baseline codigo/configs/phase1_select.json
iach-ais-venv-4/bin/python -m ais.modelo_janelas.train_windows codigo/configs/windows_j0.json
iach-ais-venv-4/bin/python -m ais.modelo_janelas.train_windows codigo/configs/windows_j50.json
```

O que **não** está no passo 4: a escolha da época e do limiar no teste e a medição final na validação (`select_on_test`, `select_windows_on_test`, `final_validation`, `postproc_validation`). Esses programas abriram o teste e a validação uma única vez, com autorização, e não se repetem: o resultado são os modelos de `codigo/modelos/`. Para ver esses passos com os modelos já escolhidos, usar os notebooks (passo 2). Os outros programas estão nos `README.md` de cada pasta de `codigo/src/ais/`.

## Testes automáticos

Verificam o código (não a qualidade do modelo), quase todos com dados inventados:

```bash
iach-ais-venv-4/bin/python -m pytest codigo/tests/
```

Esperado: `281 passed` (a 1 de dezembro de 2026). Antes de os dados existirem em `data/` (isto é, antes de correr um notebook), um teste é saltado: `280 passed, 1 skipped`.

## Usar os modelos em Python

Instalar o pacote no ambiente (uma vez):

```bash
iach-ais-venv-4/bin/python -m pip install -e . --no-deps
```

Exemplo: gravar o seguinte em `exemplo.py`, na pasta do projeto, para obter a previsão ponto a ponto de uma viagem de treino.

```python
from ais.reproducao import reproduce as rp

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
| A descarga dos dados falha | A mensagem diz o que fazer: confirmar a Internet e correr de novo, ou descarregar `128_fishing_trajs.csv` de [10.5281/zenodo.7283281](https://doi.org/10.5281/zenodo.7283281) e gravá-lo como `data/123_fishing_trajs.csv` |
| Erro de MD5 | O ficheiro em `data/` não é o do Zenodo ou ficou incompleto: apagá-lo e correr de novo |
| `Abrir o notebook a partir da pasta do projeto` | Iniciar o Jupyter na pasta que contém `codigo/src/` e `codigo/modelos/` |
| `ModuleNotFoundError` no notebook | O kernel não é o do ambiente `iach-ais-venv-4` |
| `PermissionError` ao ler `test` ou `validation` | Falta `codigo/configs/authorizations/reproducao.json` ou `pipeline.json` (vêm no repositório) |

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

Song Wu, *Detailed Labelled Fishing Trajectories from AIS*, Zenodo, [10.5281/zenodo.7283281](https://doi.org/10.5281/zenodo.7283281), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): 123 viagens e 1 026 279 pontos (o nome do ficheiro e a página dizem 128). Os dados não estão neste repositório. Divisão 70/15/15 por viagem, seed 42, em [`codigo/manifests/split_manifest_seed42.csv`](codigo/manifests/split_manifest_seed42.csv).

## Estrutura

| Pasta ou ficheiro | O que é |
|---|---|
| `reproducao.ipynb` | Repete e confere os resultados |
| `codigo/` | Código, testes e o que o código lê (tabela abaixo) |
| `documentacao/` | Documentos do projeto: LaTeX e registos do processo (tabelas abaixo) |
| `viagens/` | Galeria gerada por código: uma imagem por viagem de teste e de validação |
| `AGENTS.md`, `CLAUDE.md` | Regras seguidas pelos agentes de IA que ajudaram no projeto |
| `pyproject.toml`, `requirements.txt` | Instalação do pacote `ais` e versões das dependências |
| `LICENSE` | Todos os direitos reservados; uso só com autorização do autor ([Licença](#licença)) |
| `data/`, `results/` | Criados localmente; não versionados |

### A pasta `codigo/`

| Pasta | O que é |
|---|---|
| `src/pipeline.ipynb` | O projeto a correr, passo a passo |
| `src/ais/` | Pacote `ais`, uma pasta por parte do trabalho (ver [Código](#código-codigosrcais)) |
| `tests/` | Testes com dados sintéticos (um lê 3 viagens de treino), nas mesmas pastas que `src/ais/`; ver [`codigo/tests/README.md`](codigo/tests/README.md) |
| `modelos/` | Os três modelos congelados e os valores de referência |
| `configs/` | Configurações de treino, protocolos de seleção e autorizações de acesso (`authorizations/`) |
| `manifests/` | Divisão por viagem |

### A pasta `documentacao/processo/`

| Ficheiro | O que é |
|---|---|
| [`PROGRESS.md`](documentacao/processo/PROGRESS.md) | Estado, decisões, pendências e registo das sessões |
| [`REVISION_LOG.md`](documentacao/processo/REVISION_LOG.md) | Revisões dos documentos, com ID e cor |
| [`handoff.md`](documentacao/processo/handoff.md) | Ponto de situação para retomar o trabalho |
| [`00_projeto_e_decisoes.md`](documentacao/processo/00_projeto_e_decisoes.md) | Decisões, modelos, protocolos e referências verificadas |
| [`01_dados_e_preparacao.md`](documentacao/processo/01_dados_e_preparacao.md) | Dados e preparação |

Os PDF dos artigos ficam só localmente, no meu computador, fora do git; a lista, com títulos, autores e a chave no `references.bib`, está em [`documentacao/bibliografia/README.md`](documentacao/bibliografia/README.md).

### A pasta `documentacao/latex/`

| Subpasta | O que é |
|---|---|
| [`relatorio/`](documentacao/latex/relatorio/) | O relatório ([PDF](documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf)), com as figuras, as macros geradas, a bibliografia, o estilo IJCAI e a proposta entregue no início |
| [`guia_desenvolvimento/`](documentacao/latex/guia_desenvolvimento/guia_desenvolvimento.pdf) | O que é e para que serve cada pasta e ficheiro (também o Anexo D do relatório; texto em `guia_corpo.tex`) |
| [`investigacao_agentes/`](documentacao/latex/investigacao_agentes/comparacao_workflows.pdf) | Comparação dos fluxos de trabalho com agentes em quatro tentativas, com um kit de arranque e o script das métricas (também o Anexo B do relatório; texto em `investigacao_corpo.tex`) |

## Código (`codigo/src/ais/`)

O código está dividido numa pasta por parte do trabalho. Cada pasta tem um `README.md` com o que faz cada ficheiro; a lista completa, com os nomes antigos, está em [`codigo/src/ais/README.md`](codigo/src/ais/README.md).

| Pasta | Parte do trabalho |
|---|---|
| [`divisao_dados/`](codigo/src/ais/divisao_dados/) | Divisão das viagens em treino, teste e validação e verificações dos IDs |
| [`limpeza_dados/`](codigo/src/ais/limpeza_dados/) | Base limpa e verificações feitas só no treino |
| [`cnn_comum/`](codigo/src/ais/cnn_comum/) | O que a baseline e as janelas partilham: sequências, CNN 1D, treino e inferência |
| [`modelo_baseline/`](codigo/src/ais/modelo_baseline/) | CNN sobre a viagem completa: treino, escolha, congelamento e resultados |
| [`modelo_janelas/`](codigo/src/ais/modelo_janelas/) | CNN sobre janelas, J0 e J50 (o mesmo código, configurações diferentes) |
| [`avaliacao/`](codigo/src/ais/avaliacao/) | Métricas por ponto e por segmento, critérios de seleção e acesso controlado ao `test` e ao `validation` |
| [`medicao_final/`](codigo/src/ais/medicao_final/) | A medição única no `validation` |
| [`pos_processamento/`](codigo/src/ais/pos_processamento/) | O filtro temporal e a escolha da sua janela |
| [`galeria_viagens/`](codigo/src/ais/galeria_viagens/) | As imagens viagem a viagem e o PDF da galeria |
| [`reproducao/`](codigo/src/ais/reproducao/) | As funções dos dois notebooks e a exportação dos modelos congelados |

Com o pacote instalado (ver acima), os programas correm-se a partir da raiz com `iach-ais-venv-4/bin/python -m ais.<pasta>.<nome>`, por exemplo `python -m ais.limpeza_dados.build_clean_dataset --split train`. São o registo de como os resultados foram produzidos: a maioria precisa de `data/` e `results/`, que só existem localmente, no meu computador. Para conferir resultados, usar o notebook. Os marcados **não repetir** nos `README.md` das pastas abriram ou mediram um conjunto reservado.

## Compilar o relatório

A partir de `documentacao/latex/relatorio/`:

```bash
pdflatex -interaction=nonstopmode -output-directory=build -jobname=relatorio_IACH_DINIS_ROSA relatorio_pt.tex
```

```bash
(cd build && BIBINPUTS=..: BSTINPUTS=..: bibtex relatorio_IACH_DINIS_ROSA)
```

Depois, repetir o primeiro comando pelo menos três vezes, até o `.aux` deixar de mudar: com menos passagens, alguns números de linha aparecem entre as colunas. O PDF fica em `documentacao/latex/relatorio/build/`; o de `documentacao/latex/relatorio/` é uma cópia da versão entregue. Os números do relatório vêm das macros em `documentacao/latex/relatorio/generated/`, que não se editam à mão. O Anexo C tem a galeria (`viagens/galeria_corpo.tex`) e liga a `viagens/galeria_viagens.pdf` no ramo `main`: não mover esse ficheiro.

Os Anexos B, C e D lêem o texto dos PDF separados (`documentacao/latex/investigacao_agentes/investigacao_corpo.tex`, `viagens/galeria_corpo.tex` e `documentacao/latex/guia_desenvolvimento/guia_corpo.tex`): uma correção faz-se só nesse ficheiro e aparece nos dois PDF, depois de compilar o relatório e o PDF separado (`pdflatex comparacao_workflows.tex` ou `pdflatex guia_desenvolvimento.tex`, duas vezes, na sua pasta; a galeria com `python -m ais.galeria_viagens.build_trip_gallery_pdf`). O guia de desenvolvimento é o Anexo D, o último. O vigilante `watch_latex.sh` só reage a `relatorio_pt.tex` e `references.bib`: depois de mudar um destes ficheiros, correr `bash documentacao/latex/relatorio/watch_latex.sh --once`.

## Licença

Copyright (c) 2026 Dinis Rosa. **Todos os direitos reservados.** O repositório pode ser visto para consulta e avaliação, mas não é software livre: o código, o relatório, as figuras, a galeria, os modelos treinados e o manifesto da divisão não podem ser copiados, modificados, distribuídos nem usados sem autorização escrita do autor (pedido pelo perfil do GitHub [DinisRosa](https://github.com/DinisRosa)). O modelo de formatação do IJCAI-ECAI 2026 (`ijcai26.sty`, `named.bst`) não é deste projeto e mantém as suas condições. Os dados de origem (Song Wu, Zenodo, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) não estão no repositório e mantêm a sua licença; o que deles deriva leva também essa atribuição. Pormenores em [`LICENSE`](LICENSE).

## Versões anteriores (etiquetas git)

| Etiqueta | O que guarda |
|---|---|
| `entrega-ao-professor` | A versão que o professor tem para avaliação (o `main` do fork dele está neste commit, de 2026-12-06); o trabalho depois dela é pós-entrega |
| `antes-anexos-b-c-d` | O repositório antes de a galeria, o guia e o estudo dos agentes passarem ao modelo IJCAI e os anexos mudarem |
| `antes-reorganizacao-pastas` | O repositório antes de juntar as pastas em `codigo/` e `documentacao/` |
| `antes-reorganizacao-latex` | Os documentos LaTeX antes de irem para `latex/relatorio/`, `latex/guia_desenvolvimento/` e `latex/investigacao_agentes/` |
| `antes-reorganizacao-tests` | Os testes antes da divisão de `tests/` em pastas |
| `antes-reorganizacao-src` | O código antes da divisão de `src/ais/` em pastas |
| `antes-da-entrega` | O repositório antes desta arrumação (com os ficheiros retirados) |
| `proposta-pt-v1` | A proposta em LaTeX, antes de ser substituída pelo relatório |
| `docs-historico-v1` | Os documentos de fase já concluídos (`docs/02` a `docs/06`) |

Para ler um ficheiro guardado, por exemplo:

```bash
git show docs-historico-v1:docs/04_pos_processamento.md
```
