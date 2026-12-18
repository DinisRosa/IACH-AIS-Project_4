# REVISION_LOG — Projeto AIS

> **Registo interno.** Histórico de cada revisão dos documentos (identificador, cor, o quê e porquê), escrito pelos agentes de IA ao longo do projeto. Não é preciso para avaliar nem para correr o projeto: para isso, ver o `README.md` e o relatório. [REV-106 | cor #9C36B5]

Registo das revisões lógicas dos documentos (AGENTS.md §8). Cada revisão tem um ID sequencial estável e uma cor. O ID é a referência permanente; a cor é apenas auxiliar.

Regras:
- IDs sequenciais (REV-001, REV-002…) e nunca renumerados.
- Uma revisão pode abranger vários ficheiros e commits.
- Marcador no Markdown: `[REV-00N | cor #RRGGBB]`.
- Correspondência no LaTeX: `atualizado`, `não aplicável` ou `pendente` (com motivo).

## Paleta

| ID | Cor | Hexadecimal | RGB |
|---|---|---|---|
| REV-001 | Vermelho | `#C62828` | (198, 40, 40) |
| REV-002 | Azul | `#1565C0` | (21, 101, 192) |
| REV-003 | Verde | `#2E7D32` | (46, 125, 50) |
| REV-004 | Roxo | `#6A1B9A` | (106, 27, 154) |
| REV-005 | Azul-petróleo | `#00838F` | (0, 131, 143) |
| REV-006 | Castanho | `#6D4C41` | (109, 76, 65) |
| REV-007 | Rosa | `#AD1457` | (173, 20, 87) |
| REV-008 | Verde-azulado | `#00695C` | (0, 105, 92) |
| REV-009 | Índigo | `#283593` | (40, 53, 147) |
| REV-010 | Ocre | `#8D6E00` | (141, 110, 0) |
| REV-011 | Laranja | `#E65100` | (230, 81, 0) |
| REV-012 | Cinzento-ardósia | `#455A64` | (69, 90, 100) |
| REV-013 | Oliva | `#808000` | (128, 128, 0) |
| REV-014 | Lilás | `#9575CD` | (149, 117, 205) |
| REV-015 | Turquesa | `#26A69A` | (38, 166, 154) |
| REV-016 | Amarelo-torrado | `#F57F17` | (245, 127, 23) |
| REV-017 | Rosa-choque | `#FF4081` | (255, 64, 129) |
| REV-018 | Azul-ardósia | `#5C6BC0` | (92, 107, 192) |
| REV-019 | Azul-celeste | `#0288D1` | (2, 136, 209) |
| REV-020 | Cinzento-azulado | `#607D8B` | (96, 125, 139) |
| REV-021 | Magenta | `#D500F9` | (213, 0, 249) |
| REV-022 | Verde-azulado escuro | `#00897B` | (0, 137, 123) |

## Revisões

### REV-001 — Confirmação da seed e das proporções da divisão

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Vermelho `#C62828`, RGB (198, 40, 40).
- **O quê:** confirmada a seed `42` e a divisão 70/15/15 por ID completo. Regra de arredondamento: validação e teste arredondados ao inteiro mais próximo; treino recebe o resto.
- **Porquê:** a divisão tem de estar fixada antes de qualquer exploração (docs/01 §2-§3).
- **Ficheiros e secções afetados:**
  - `docs/01_preparacao_comum.md` §3: proporções e seed marcadas como confirmadas.
  - `docs/00_contexto_projeto_dicionario_dados.md` §15, ponto 2.
  - `scripts/create_split_manifest.py` (novo): gera o manifesto.
  - `manifests/split_manifest_seed42.csv` (gerado, não versionado pela regra `*.csv`).
- **Correspondência no LaTeX (`latex/proposta_pt.tex`):** **pendente**. A proposta original fala em divisão por navio. Falta decidir se o texto da proposta deve refletir a divisão por viagem. Não alterado nesta revisão.
- **Validação:**
  - Manifesto: 123 IDs (87 treino, 18 validação, 18 teste). Cada ID num só conjunto; cobertura completa; soma das linhas = 1 026 279.
  - Reexecução do script dá o mesmo SHA-256 (`d56918bc65f9bebc6aa0a01a1e82213fda2404a9dfab9f39b3a1858c52733539`).
- **Pendentes:**
  - Diferença 128 (documentos) vs 123 (ficheiro e LaTeX): documentos corrigidos em REV-004. Por fechar no PDF da proposta, se o PDF ainda disser 128.
  - Decidir se o manifesto deve ser versionado.

### REV-002 — Decisões de âmbito: overlaps prioritários e fuso horário ignorado

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul `#1565C0`, RGB (21, 101, 192).
- **O quê:**
  - Os overlaps 0% e 50% são prioritários. Os 25% e 75% ficam para decisão posterior.
  - O fuso horário de `t` é ignorado. Não é necessário para o projeto.
- **Porquê:** decisões explícitas do utilizador.
- **Ficheiros e secções afetados:**
  - `docs/00_5_orientacoes_execucao_decisoes.md` (secção "Protocolo e dúvidas"): pergunta substituída pela decisão.
  - `docs/00_contexto_projeto_dicionario_dados.md` §18: fuso horário marcado como ignorado.
- **Correspondência no LaTeX:** **não aplicável**. A proposta não define a prioridade dos overlaps.
- **Validação:** não aplicável (decisão, não código).
- **Pendentes:**
  - Decidir mais tarde se os overlaps 25% e 75% entram no âmbito.

### REV-003 — Verificação de unidades e convenções no treino

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde `#2E7D32`, RGB (46, 125, 50).
- **O quê:** registados os resultados de `scripts/check_units_train.py` sobre o conjunto de treino. Confirmadas as unidades de `x`, `y`, `distance_gap`, `time_gap`, `euc_speed`, `bearing` e `signed_turn`. `distanceToShore` ficou por confirmar.
- **Porquê:** as unidades têm de estar confirmadas antes de recalcular variáveis (docs/01 §5).
- **Ficheiros e secções afetados:**
  - `scripts/check_units_train.py` (novo).
  - `docs/00_contexto_projeto_dicionario_dados.md` §18: subsecção "Estado das dúvidas".
  - `requirements.txt`: `matplotlib==3.10.9` (necessário para gerar os gráficos).
  - `results/units_check_train/` (gráficos e `summary.json`, gerados, não versionados).
- **Correspondência no LaTeX:** **pendente**. Não há impacto metodológico na proposta, mas as unidades devem ser refletidas no texto quando a proposta for revista.
- **Validação:**
  - Execução apenas sobre o treino: 713 854 linhas e 713 767 pares consecutivos. Validação e teste não foram lidos além do `id`.
  - Reexecução e hashes registados em `summary.json`.
- **Resultados (medianas):**
  - `x`/`y` vs haversine ≈ 1,002. `distance_gap` / distância plana = 1,0000. Logo, x/y e `distance_gap` em metros num referencial plano.
  - `time_gap` / Δt = 1,0. Logo, segundos.
  - `euc_speed` / (`distance_gap`/`time_gap`) = 1,94384. Logo, nós.
  - `bearing` = azimute inicial do ponto anterior para o atual. Logo, graus a partir do norte.
  - `signed_turn` = variação de `bearing`, normalizada para (-180, 180]. Logo, graus.
- **Anomalias não quantificadas:** `distance_gap` com razão mínima ~0,48; `time_gap` com razão mínima 1/3; `signed_turn` com diferença máxima ~175°.
- **Pendentes:**
  - Quantificar e tratar as anomalias no marco 2 (limpeza).
  - `distanceToShore`: unidade não confirmada. Metros é a hipótese mais plausível.
  - CRS exato de x/y e de longitude/latitude.

### REV-004 — Coerência documental após REV-001 a REV-003

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Roxo `#6A1B9A`, RGB (106, 27, 154).
- **O quê:** alinhamento de todos os Markdown com o estado real do projeto.
  - `PROGRESS.md`: reescrito com estado atual, artefactos e pendentes. Removido "REVISION_LOG por criar".
  - `AGENTS.md`: exemplos de ambiente trocados de `.venv` para `iach-ais-venv-4`; referência à seed 42 e ao manifesto; referência ao `latex/proposta_pt.tex` existente.
  - `README.md`: estrutura completa (scripts, manifests, requirements, REVISION_LOG, PROGRESS, results).
  - `docs/00`: número de viagens corrigido (123 IDs no ficheiro); tabela de unidades atualizada com os resultados de REV-003; dúvidas atualizadas.
  - `docs/00_5`: estado do código atualizado (executado sobre treino; modelos ainda não).
  - `docs/01`: regra de arredondamento definida (REV-001).
- **Porquê:** a documentação tinha afirmações que já não correspondiam ao estado do projeto, como "ainda não existe" e "hipótese" para unidades já verificadas.
- **Ficheiros afetados:** `PROGRESS.md`, `REVISION_LOG.md`, `AGENTS.md`, `README.md`, `docs/00_contexto_projeto_dicionario_dados.md`, `docs/00_5_orientacoes_execucao_decisoes.md`, `docs/01_preparacao_comum.md`.
- **Correspondência no LaTeX (`latex/proposta_pt.tex`):** **pendente**. O ficheiro não foi alterado. Há contagens diferentes (86/19/18 vs 87/18/18), descrições de implementações que não existem e uma lista de características diferente. Ver `PROGRESS.md`, secção "Inconsistências do LaTeX".
- **Validação:** pesquisa por texto desatualizado (`.venv`, "ainda por criar", "128", "70/15/15", "hipótese" nas unidades) em todos os MDs, e revisão dos resultados.
- **Pendentes:**
  - Decidir como tratar o LaTeX (rever ou manter a versão atual).
  - Esclarecer a discrepância 86/19/18 vs 87/18/18.

### REV-005 — Reescrita de `latex/proposta_pt.tex` a partir da proposta IAHC (PDF)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul-petróleo `#00838F`, RGB (0, 131, 143). Aplicada apenas no marcador do registo; o `.tex` **não** usa esta cor, por instrução do utilizador.
- **O quê:**
  - Reescrito `latex/proposta_pt.tex` a partir de `latex/proposta_IAHC_DINIS_ROSA.pdf` (texto original).
  - Removidas todas as cores de tentativas anteriores: verde, amarelo e roxo. Mantido o **vermelho**, por indicação do utilizador (`human-on-the-loop`, o inspetor a supervisionar e o número 123).
  - Removido o texto que descrevia implementações inexistentes (BiGRU, quatro baselines, normalização por mediana e IQR, `t_rel`, janelas de 30 minutos, o caso da trajetória `219429000-2`, resultados de regressão logística e random forest no treino).
  - Número de trajetórias: **123** (PDF dizia 128).
  - Divisão: **por ID completo**, 70/15/15, semente 42, em vez de por navio (PDF). Explicitado que trajetórias do mesmo navio podem ficar em conjuntos diferentes, sem generalização para navios inéditos.
  - Descrição dos dados: 13 colunas, das quais 12 atributos e o rótulo (PDF dizia 13 atributos).
  - Caminho do estilo IJCAI corrigido para `FormattingGuidelines-IJCAI-ECAI-26/` (relativo a `latex/`). O caminho `../` original não resolvia a partir de `latex/`.
- **Porquê:** o utilizador pediu para recomeçar a partir da proposta IAHC, sem o texto de tentativas anteriores.
- **Ficheiros afetados:** `latex/proposta_pt.tex`.
- **Correspondência no LaTeX:** **atualizado**. Este é o próprio ficheiro. Resolve as pendências de REV-001, REV-003 e REV-004 para o `.tex`.
- **Validação:**
  - Compilação com `pdflatex` e `bibtex` a partir de `latex/`, com saída para uma pasta de rascunhos fora do repositório. Resultado: 3 páginas, sem citações nem referências por resolver.
  - Único aviso: `kaggleAIS` em `latex/references.bib` não tem autor (`Warning--to sort, need author or key`). Não alterado.
- **Pendentes:**
  - Decidir se o PDF IAHC deve ser atualizado (ainda diz 128 e divisão por navio).
  - Completar a entrada `kaggleAIS` em `references.bib`.
  - A proposta menciona HMM e Wu et al. como baselines. O `AGENTS.md` fixa o âmbito mínimo sem HMM nem Wu. Confirmar qual prevalece.

### REV-006 — Decisões do utilizador: PDF IAHC intocado, baselines fora por agora, manifesto versionado, autor do dataset

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Castanho `#6D4C41`, RGB (109, 76, 65). Só marcador do registo.
- **O quê:**
  - `latex/proposta_IAHC_DINIS_ROSA.pdf`: **não alterar**. É a versão entregue ao professor.
  - HMM e Wu et al. como baselines: **ficam de fora por agora** por falta de tempo. O `AGENTS.md` mantém-se como fonte fixa. Se houver tempo, retomam-se.
  - `.gitignore`: o manifesto `manifests/split_manifest_seed42.csv` passa a ser versionado, com exceção explícita à regra `*.csv`.
  - `latex/references.bib`, entrada `kaggleAIS`: autor corrigido. A fonte original é o Zenodo, com autor Song Wu (Université Libre de Bruxelles), DOI 10.5281/zenodo.7283281, licença CC BY 4.0, publicado em 2022-11-04. O Kaggle é um espelho (utilizador `thedevastator`). O ano 2026 anterior estava errado.
- **Porquê:** pedido do utilizador.
- **Ficheiros afetados:** `.gitignore`, `latex/references.bib`, `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **atualizado** na bibliografia. O texto do `.tex` não muda com esta revisão. A referência de dados passa a `[Wu, 2022]`.
- **Validação:** `git check-ignore` confirma que o manifesto não está ignorado. Recompilação com `bibtex` sem avisos de autor; a citação `[Wu, 2022]` resolve-se no PDF.
- **Pendentes:**
  - Discrepância de contagens do dataset: o ficheiro Zenodo chama-se `128_fishing_trajs.csv` e a página diz 128 trajetórias. O ficheiro local tem 123 IDs únicos e o mesmo tamanho (~169,6 MB). Confirmar se o ficheiro local é o mesmo e por que razão há 123 IDs.
  - Baselines HMM e Wu et al.: decidir mais tarde.

### REV-007 — Coerência após confirmação de 123 viagens e decisões de REV-006

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Rosa `#AD1457`, RGB (173, 20, 87). Só marcador do registo.
- **O quê:**
  - Confirmado por `scripts/verify_trip_count.py`: 123 IDs únicos, 1 026 279 linhas, igual ao manifesto.
  - `PROGRESS.md`: reescrito com decisões vigentes, pendentes resolvidas e tabela de artefactos.
  - `README.md`: estrutura e scripts atualizados (manifesto versionado, `verify_trip_count.py`, REV-007).
  - `docs/00` §1 (dataset): 123 confirmados; 128 explicado como cifra do Zenodo e da proposta PDF.
  - `AGENTS.md` §6: regra dos CSV atualizada com a exceção do manifesto (REV-006). Nenhuma regra metodológica mudou.
- **Porquê:** após REV-006 e a verificação de contagem, havia documentos com pendências já resolvidas.
- **Ficheiros afetados:** `PROGRESS.md`, `README.md`, `AGENTS.md`, `docs/00_contexto_projeto_dicionario_dados.md`, `REVISION_LOG.md`, `scripts/verify_trip_count.py` (novo).
- **Correspondência no LaTeX:** **não aplicável**. O `.tex` já diz 123 e não é afetado. O PDF IAHC não se altera.
- **Validação:** pesquisa textual por "128", "não versionado", "pendente de decisão" e "sem autor" nos MDs. As ocorrências restantes são históricas ou explicam a cifra do Zenodo.
- **Pendentes:** nenhum para esta revisão.

### REV-008 — Unidades e CRS confirmados pelo README oficial do Zenodo

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde-azulado `#00695C`, RGB (0, 105, 92).
- **O quê:** `docs/00` atualizado com a fonte oficial:
  - `distanceToShore` em **metros**, distância à costa da Dinamarca (confirmado).
  - `x` e `y` em **SRID 25832** (ETRS89 / UTM zona 32N, EPSG:25832).
  - Longitude e latitude: CRS não indicado; hipótese WGS84 (EPSG:4326), por confirmar.
  - `euc_speed`: o README diz "knots/hour", o que confirma nós (a unidade "por hora" é redundante).
- **Porquê:** o utilizador pediu confirmação de `distanceToShore` e a explicação dos CRS. O README do Zenodo (`128_fishing_trajs_README.txt`, 602 bytes, publicado com o dataset) é a fonte primária.
- **Ficheiros afetados:** `docs/00_contexto_projeto_dicionario_dados.md` (tabela §8, §18), `REVISION_LOG.md`, `PROGRESS.md` (a seguir).
- **Correspondência no LaTeX:** **não aplicável**. A proposta não especifica unidades.
- **Validação:** README obtido em `https://zenodo.org/records/7283281/files/128_fishing_trajs_README.txt` (HTTP 200). Coerente com o treino: distâncias em metros (REV-003) e nós (REV-003).
- **Pendentes:**
  - Confirmar o CRS de longitude/latitude (hipótese WGS84 por verificar com uma projeção de referência, p.ex. `pyproj`, se autorizado instalar).
  - Método de cálculo de `distanceToShore` (não documentado).
- **Verificação adicional (REV-008):** MD5 do `data/123_fishing_trajs.csv` local = `c5953081f511e228b19e46ca85fe304f`, igual ao publicado no Zenodo para `128_fishing_trajs.csv`. Logo é o ficheiro oficial, e as 123 viagens são o conteúdo real. O "128" é só o nome do ficheiro e da proposta.

### REV-009 — Base limpa do treino com bases X, Y, T e distanceToShore

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Índigo `#283593`, RGB (40, 53, 147).
- **O quê:**
  - Criado `scripts/build_clean_dataset.py`. Bases copiadas do original: `x`, `y`, `t`, `distanceToShore`, `label`.
  - Recalculados por viagem: `time_gap_calc_s`, `distance_gap_calc_m`, `bearing_calc_deg`, `signed_turn_calc_deg`, `speed_calc_mps`.
  - `target` binário: 1 pesca (`02-fishing`, `04-fishing`), 0 navegação (`01-sailing`, `03-sailing`, `05-sailing`). Rótulo desconhecido gera erro.
  - Saída: `data/123_fishing_trajs_clean_train.parquet`. Só conjunto de **treino** (713 854 linhas, 87 viagens).
  - Sumário: `results/clean_train/summary.json`, com hashes de entrada e saída.
  - Nenhuma linha removida. Primeiro ponto de cada viagem (87) com valores ausentes nas grandezas que dependem do anterior.
  - `pyarrow==26.0.1` adicionado a `requirements.txt`, para ler e escrever Parquet.
- **Porquê:** pedido do utilizador: base nova, limpa, ordenada por id e tempo, com X, Y, T e distanceToShore como bases.
- **Ficheiros afetados:** `scripts/build_clean_dataset.py` (novo), `requirements.txt`, `README.md`, `REVISION_LOG.md`, `PROGRESS.md`. Saída em `data/` (ignorada pelo git).
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação (só treino):**
  - `time_gap` recalculado difere do original em mais de 1e-6 s em **1,4·10⁻⁶** dos pares (cerca de 10 pares). As anomalias de 1/3 eram casos pontuais.
  - `distance_gap` recalculado (distância plana de x,y) difere do original em mais de 1e-3 m na mesma fração. Mediana da diferença 1,5·10⁻⁹ m: o original foi calculado a partir de x e y.
  - `signed_turn` recalculado difere do original em mais de 1° em **2,8·10⁻⁶** dos pares.
  - `bearing` recalculado a partir de x,y difere do original em mais de 1° em **54 %** dos pares (mediana 1,08°, percentil 95 de 2,58°). É o esperado: `bearing` original está em norte verdadeiro (lat/lon) e o recalculado em norte da grelha UTM. A diferença é a convergência de meridianos. `signed_turn` não é afetado, porque a convergência é quase constante dentro de cada viagem e cancela na variação.
- **Pendentes:**
  - Decidir a base de `bearing`: manter o da grelha (x,y, consistente com as outras features), ou usar o original (norte verdadeiro). Não é o mesmo ângulo.
  - Validação e teste: só depois de autorização explícita do utilizador. Não foram processados.
  - Decidir a regra das anomalias restantes (poucas, ~10 pares de tempo). A limpeza por remoção ou marcação continua pendente.

### REV-010 — Atualização automática de PROGRESS e REVISION_LOG em cada interação

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Ocre `#8D6E00`, RGB (141, 110, 0).
- **O quê:** `AGENTS.md` §5 recebe a regra de atualização automática: no fim de cada interação que altere ficheiros, decisões, validações ou pendentes, o agente atualiza `PROGRESS.md` e `REVISION_LOG.md` sem pedido. Sem entradas vazias quando não há alterações. Verificação de coerência antes de terminar.
- **Porquê:** pedido do utilizador. Os registos estavam a ficar para trás e exigiam pedido explícito.
- **Ficheiros afetados:** `AGENTS.md` §5.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** leitura da alteração em `AGENTS.md`. Não há código.
- **Pendentes:** nenhum.

### REV-011 — Decisões de base: bearing pela grelha e distanceToShore aceite

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Laranja `#E65100`, RGB (230, 81, 0). Só marcador do registo.
- **O quê:**
  - `bearing` mantém-se calculado a partir de x,y (norte da grelha UTM). Não se usa o `bearing` original (norte verdadeiro).
  - `distanceToShore` aceite como correto tal como está no dataset. Não se procura o mapa da costa nem se verifica a sua origem.
- **Porquê:** decisão do utilizador. Coerência com x,y. Verificar `distanceToShore` exigiria mapa de costa e posição, com custo de recursos que o projeto não comporta.
- **Verificação (só treino):** a base limpa do treino não tem anomalias criadas pelo cálculo. `time_gap` e `distance_gap` recalculados coincidem com os originais (diferença acima de 1e-6 em 1,4·10⁻⁶ dos pares). As anomalias existentes estão nos próprios x, y, t, não no cálculo:
  - 87 primeiros pontos sem anterior (já documentados).
  - `time_gap` até 47 172 s (cerca de 13 h) e mínimo 1 s. Nenhum valor ≤ 0. Nenhum `(id, t)` repetido.
  - `distance_gap` máximo 14 797 m num único passo. Velocidade máxima implícita cerca de 90,7 kn; p99,9 de 15,3 kn.
  - `signed_turn`: 3 717 pares com |variação| > 170°, o que indica inversões de rumo reais ou saltos de posição. Nenhum valor fora de (-180, 180].
- **Ficheiros afetados:** `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Pendentes:**
  - Definir a regra para as anomalias de `time_gap`, `distance_gap` e `signed_turn` (marcar, remover ou manter). Esta regra é o Marco 2.
  - Validação e teste: só depois de autorização explícita.

### REV-012 — Anomalias mantidas como estão nos dados

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Cinzento-ardósia `#455A64`, RGB (69, 90, 100). Só marcador do registo.
- **O quê:** nenhuma anomalia é removida, marcada ou corrigida em `time_gap`, `distance_gap`, `signed_turn` ou `speed`. Um gap de 13 h fica como gap de 13 h. Uma velocidade de 90 nós fica como 90 nós. O dataset é tratado como ele próprio.
- **Porquê:** decisão do utilizador. As anomalias são poucas e isoladas, e o modelo deve aprender com dados tal como existem na prática, sem limpeza adicional.
- **Ressalva registada:** a frequência ainda não está medida. Há 3 717 pares com `signed_turn` acima de 170° no treino (cerca de 0,5 %). A contagem de saltos acima de um limiar de velocidade não foi feita. Se estes números forem altos, a decisão deve ser revista.
- **Ficheiros afetados:** `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Pendentes:**
  - Medir a frequência de saltos e de inversões de rumo no treino, para confirmar que são poucos.
  - Validação e teste: só depois de autorização explícita.

### REV-013 — Anomalias explícitas no relatório como teste de robustez

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Oliva `#808000`, RGB (128, 128, 0). Aplicada no `.tex` pela macro `\revtext{rev013}` (parágrafo de Materiais e Dados). Corrigida de `#556B2F` porque essa cor não era visível de forma fiável no PDF; `#808000` é a cor oliva padrão do LaTeX (`olive`).
- **O quê:** `latex/proposta_pt.tex`, secção Materiais e Dados: acrescentado um parágrafo que declara que as anomalias são mantidas, sem limpeza, e que a robustez a elas faz parte da avaliação.
- **Porquê:** decisão do utilizador. O sistema destina-se a dados AIS ao momento, onde estes erros ocorrem. Tratá-los na preparação tornaria a avaliação otimista.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `REVISION_LOG.md`, `PROGRESS.md`. O PDF entregue ao professor (`latex/proposta_IAHC_DINIS_ROSA.pdf`) não foi alterado.
- **Correspondência no LaTeX:** `latex/proposta_pt.tex` alterado. Parágrafo novo em Materiais e Dados, em cor `rev013`, com a macro `\revtext`. Compilação verificada sem erros (`latex/build/`, ignorado pelo git).
- **Pendentes:**
  - Compilação verificada: `pdflatex` sem erros, em `latex/build/`.
  - Decidir se a avaliação de robustez a anomalias entra como estudo próprio na secção Avaliação.

### REV-014 — Regra explícita: toda a alteração ao LaTeX leva cor

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Lilás `#9575CD`, RGB (149, 117, 205). Só marcador do registo.
- **O quê:** `AGENTS.md` §8 passa a dizer de forma explícita que toda a alteração ao `.tex` (texto novo ou substituído) é colorida com a cor do seu ID, pela macro `\revtext`, e que nenhuma revisão fica com cor por atribuir. REV-011 e REV-012 passam a ter cor (laranja e cinzento-ardósia). Antes estavam marcadas "a atribuir". O preâmbulo de `latex/proposta_pt.tex` define `\definecolor{rev013}` e `\revtext`.
- **Porquê:** pedido do utilizador: a regra já tinha sido dada, mas não estava escrita no `AGENTS.md`.
- **Ficheiros afetados:** `AGENTS.md` §8, `REVISION_LOG.md`, `PROGRESS.md`, `latex/proposta_pt.tex` (preâmbulo e parágrafo REV-013).
- **Correspondência no LaTeX:** **não aplicável** a esta revisão. É uma regra do processo, sem texto da proposta. O parágrafo REV-013 já foi atualizado.
- **Validação:** `pdflatex` sem erros após a alteração.
- **Pendentes:** nenhum.

### REV-015 — Bases limpas de validação e teste

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Turquesa `#26A69A`, RGB (38, 166, 154). Só marcador do registo.
- **O quê:**
  - `scripts/build_clean_dataset.py` aceita `--split train|validation|test` (por defeito, `train`). Cada conjunto gera o seu ficheiro e o seu sumário.
  - Gerados `data/123_fishing_trajs_clean_validation.parquet` e `data/123_fishing_trajs_clean_test.parquet`, além do treino.
  - Cada conjunto é construído só com as viagens do seu split, segundo o manifesto. O script falha se as viagens não coincidirem com o manifesto.
- **Porquê:** autorização explícita do utilizador em 2026-11-23 para processar validação e teste. O utilizador considera que não há fuga de dados, porque nenhum valor de validação ou teste é usado para ajustar o processamento.
- **Ficheiros afetados:** `scripts/build_clean_dataset.py`, `README.md`, `REVISION_LOG.md`, `PROGRESS.md`. Saídas em `data/` e `results/` (ignoradas pelo git).
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação (contagens, sem análise de resultados):**
  - Total de linhas: 713 854 (treino) + 209 016 (validação) + 103 409 (teste) = 1 026 279, igual ao CSV original.
  - Viagens: 87 + 18 + 18 = 123, iguais ao manifesto.
  - Sem `time_gap` nulo ou negativo fora do primeiro ponto de cada viagem.
  - Proporção de pesca (`target` = 1): treino 0,754; validação 0,832; teste 0,612. Diferença natural entre conjuntos, não corrigida.
- **Pendentes:**
  - Testes sintéticos da função de construção.
  - Medir a frequência de saltos e de inversões de rumo.
  - Push: feito pelo utilizador.

### REV-016 — Testes sintéticos e correção de `wrap_180`

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Amarelo-torrado `#F57F17`, RGB (245, 127, 23). Só marcador do registo.
- **O quê:**
  - Criada a pasta `tests/` com `test_build_clean_dataset.py`: 10 testes com dados inventados. Cobrem: barco parado, linha reta a norte, rumo a leste, curva positiva no sentido do relógio, rotação pelo zero (350° para 10° dá +20°), primeiro ponto sem anterior, viagens que não se misturam, mapeamento do `target` e rótulo desconhecido.
  - Correção em `scripts/build_clean_dataset.py`: `wrap_180` passa a devolver (-180, 180], como a documentação já dizia. Antes, um ângulo de exatamente 180° saía como -180°.
- **Porquê:** o teste de `wrap_180(180)` falhou e revelou a discrepância entre código e documentação.
- **Verificação:** `pytest tests/` passa (10 testes). Os três conjuntos foram regenerados. O treino ficou igual ao anterior (comparação de conteúdo). Nenhum valor de 180° ou -180° no treino.
- **Ficheiros afetados:** `tests/test_build_clean_dataset.py` (novo), `scripts/build_clean_dataset.py`, `README.md`, `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Pendentes:** medir a frequência de saltos e de inversões de rumo no treino (aguarda pedido de revisão do Marco 2).

### REV-017 — Contagem de saltos e inversões de rumo por viagem (treino)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Rosa-choque `#FF4081`, RGB (255, 64, 129). Só marcador do registo.
- **O quê:**
  - `scripts/count_anomalies_train.py`: conta, por viagem, pares com velocidade acima de 30 nós (salto) e pares com |variação de rumo| acima de 170° (inversão). Só lê o treino e não altera dados.
  - Saídas em `results/anomalies_train/`: `per_trip.csv`, `summary.json`, `jumps_per_trip.png` e `inversions_per_trip.png`.
  - `tests/test_count_anomalies_train.py`: 5 testes sintéticos da contagem e do resumo.
- **Porquê:** pedido do utilizador: contagem por viagem, médias e medianas, e dois gráficos, para confirmar a escala das anomalias antes da revisão do Marco 2. O limiar de 30 nós é um valor de trabalho, não validado.
- **Resultados (treino, 87 viagens):**
  - Saltos acima de 30 nós: 55 no total, em 4 viagens. Média 0,63, mediana 0. Uma viagem tem 48 (`220099000-3`). Taxa de 0,077 por mil pares.
  - Inversões acima de 170°: 3 717 no total, em 70 viagens. Média 42,7, mediana 3. Duas viagens concentram 68 % do total: `219028021-2` com 1 517 (6,4 % dos pares) e `220099000-3` com 1 018 (4,2 %). Taxa de 5,2 por mil pares.
  - 83 viagens sem nenhum salto e 17 sem nenhuma inversão.
- **Ficheiros afetados:** `scripts/count_anomalies_train.py` (novo), `tests/test_count_anomalies_train.py` (novo), `README.md`, `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Pendentes:**
  - Decidir se as inversões concentradas em poucas viagens são erro ou comportamento real (por exemplo, pesca em zigue-zague). Só contar não o distingue.
  - Revisão do Marco 2 pelo utilizador antes do Marco 3.

### REV-018 — Subsecção «Tratamento dos dados» na proposta

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul-ardósia `#5C6BC0`, RGB (92, 107, 192).
- **O quê:** `latex/proposta_pt.tex` ganha a subsecção «Tratamento dos dados», dentro de Materiais e Dados, antes de Avaliação. Descreve: manutenção das anomalias (REV-012 e REV-013); a função de recálculo por viagem (`time_gap`, `distance_gap`, `bearing`, `signed_turn`, velocidade em nós e `target`); o tratamento do primeiro ponto; a concordância com os valores originais acima de 99,99 % dos pares; a convergência de cerca de 1° no rumo; a distância à costa usada sem verificação; e a aplicação por conjunto com base no manifesto e testes sintéticos.
- **Porquê:** pedido do utilizador: o texto sobre gaps (REV-013) pertence aos dados, e a proposta deve descrever o tratamento feito.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `REVISION_LOG.md`, `PROGRESS.md`.
- **Correspondência no LaTeX:** **atualizado**. O parágrafo de REV-013 foi movido para esta subsecção, e o texto novo está em cor REV-018. O texto anterior de REV-013 fica no histórico do Git e no registo.
- **Validação:** `pdflatex` sem erros. A cor azul-ardósia aparece no PDF (página com a subsecção).
- **Pendentes:** confirmar com o utilizador o texto da subsecção antes de a considerar final.

### REV-020 — Alinhamento de todos os documentos com as decisões REV-011 a REV-019

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Cinzento-azulado `#607D8B`, RGB (96, 125, 139). No `.tex`, só no passo 1 do pipeline (`\revtext{rev020}`).
- **O quê:** atualizadas as descrições que tinham ficado para trás:
  - `latex/proposta_pt.tex`, passo 1 do pipeline: deixa de falar de tratamento de outliers e gaps e passa a descrever o recálculo a partir de x, y e t, sem remoção de anomalias, e a seleção das características.
  - `docs/00_contexto_projeto_dicionario_dados.md`: exceção de REV-015 na política de desenvolvimento; features decididas (REV-019); distanceToShore aceite (REV-011); anomalias quantificadas (REV-017) e mantidas (REV-012); dúvidas atualizadas.
  - `docs/01_preparacao_comum.md`: lista de características passa a «decididas» (REV-019).
  - `docs/04_especificacao_funcoes_preparacao.md`: `feature_cols` decidida (REV-019).
  - `README.md`: estado (Marco 2 fechado, Marco 3 à espera) e intervalo de revisões.
  - `PROGRESS.md`: estado atual reescrito (scripts, testes, bases dos três conjuntos, leituras de validação e teste) e decisões vigentes acrescentadas.
- **Porquê:** pedido do utilizador: os documentos devem estar todos em concordância com as decisões.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `docs/00_contexto_projeto_dicionario_dados.md`, `docs/01_preparacao_comum.md`, `docs/04_especificacao_funcoes_preparacao.md`, `README.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado** no passo 1 do pipeline. Compilação verificada sem erros.
- **Validação:** `pdflatex` sem erros. Verificação por leitura dos textos alterados.
- **Pendentes:**
  - `AGENTS.md` não foi alterado (é o ficheiro fixo de regras).
  - `docs/02`, `docs/03`, `docs/05` e `docs/06` já usam as quatro features corretas, sem alterações.
  - Marco 3 só começa com aprovação do utilizador.

### REV-021 — Reorganização do pipeline: CNN 1D de referência antes do janelamento

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Magenta `#D500F9`, RGB (213, 0, 249). No `.tex`, em `\revtext{rev021}`.
- **O quê:**
  - Decisão do utilizador: o modelo é uma **CNN 1D** que devolve uma probabilidade por ponto. A ordem de trabalho é: (1) pré-processamento, concluído; (2) CNN 1D de referência sobre a viagem completa, para obter valores de referência; (3) janelamento com sobreposição e a mesma CNN 1D sobre janelas, para estudar o efeito da sobreposição; (4) pós-processamento temporal; (5) saída e explicabilidade.
  - `latex/proposta_pt.tex`: objetivos 1 e 2 (a CNN 1D passa a ser explícita; o janelamento sai do pré-processamento), abordagem em cinco etapas com a mesma arquitetura nas fases 2 e 3, e figura do pipeline reorganizada (fundo cinzento no bloco de referência).
  - `docs/00_5_orientacoes_execucao_decisoes.md`: marcos 3 e 4 com a CNN 1D de referência e o janelamento.
  - `README.md`: descrição do modelo e da ordem.
- **Porquê:** pedido do utilizador: o pré-processamento e a limpeza estão concluídos; a CNN treina primeiro sobre viagens completas, para servir de referência, e só depois se estudam janelas e sobreposição.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `docs/00_5_orientacoes_execucao_decisoes.md`, `README.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. Compilação verificada sem erros. A figura foi inspecionada visualmente.
- **Validação:** `pdflatex` sem erros; figura e texto verificados na página 2 do PDF.
- **Pendentes:**
  - Aprovação do utilizador para o Marco 3.
  - Política de valores ausentes na CNN (proposta: excluir os 87 primeiros pontos e mascarar os restantes).
  - Os documentos `docs/02`, `docs/03`, `docs/05` e `docs/06` já descrevem a CNN nesta ordem. Não foram alterados.

### REV-022 — Política de valores ausentes na CNN e início oficial do Marco 3

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde-azulado escuro `#00897B`, RGB (0, 137, 123). No `.tex`, em `\revtext{rev022}`.
- **O quê:**
  - **Aprovado pelo utilizador:** política para valores ausentes. Nenhuma linha é removida. Os dois primeiros pontos de cada viagem não têm `time_gap`, `speed` e `signed_turn` (o segundo só não tem `signed_turn`). Esses valores são preenchidos com zero e marcados por um indicador de ausência (máscara) por característica. Esses pontos ficam fora da função de perda. A mesma regra aplica-se a treino, validação e teste.
  - **Nota de interpretação:** a proposta aprovada falava em excluir os primeiros pontos. Os dados mostram que o segundo ponto também não tem `signed_turn` (87 casos em treino). Por isso a regra abrange os dois primeiros pontos. Se preferires excluir esses pontos das entradas em vez de preencher, diz-me.
  - **Marco 3 oficialmente em curso**, aprovado pelo utilizador.
- **Porquê:** decisão do utilizador. A regra evita remover dados e distingue ausência de zero físico, como exigido em `docs/04`.
- **Ficheiros afetados:** `docs/00_contexto_projeto_dicionario_dados.md`, `docs/01_preparacao_comum.md`, `docs/04_especificacao_funcoes_preparacao.md`, `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**, na subsecção «Tratamento dos dados», em cor REV-022. Compilação verificada sem erros.
- **Validação:** `pdflatex` sem erros. Verificação por leitura das alterações.
- **Pendentes:**
  - Ver a lista de próximos passos do Marco 3 em `PROGRESS.md`.
  - Push, por conta do utilizador.

- **Correção (2026-11-23, mesma revisão REV-022):**
  - Quais os pontos com ausências: o **primeiro** ponto de cada viagem não tem `time_gap`, `speed` nem `signed_turn`. O **segundo** só não tem `signed_turn`. A versão anterior dizia que os dois primeiros não tinham as três grandezas, o que estava errado.
  - Porque é que o segundo não tem `signed_turn`: `bearing` existe a partir do segundo ponto (é o rumo do primeiro intervalo). `signed_turn` é a diferença entre dois rumos consecutivos, por isso precisa de dois intervalos. No segundo ponto só há um.
  - O primeiro ponto **mantém-se** no conjunto, com valores ausentes, por decisão do utilizador.
  - A entrada dos pontos iniciais na função de perda **não está decidida**. A versão anterior dizia que ficavam fora, sem confirmação. Fica como pendente.
- **Decisão final (2026-11-23, mesma revisão REV-022):** o primeiro ponto tem `time_gap`, `speed` e `signed_turn` a zero, com máscara. O segundo tem `signed_turn` a zero, com máscara. Não se inventa `bearing` para o primeiro ponto, porque isso criaria uma curva falsa no segundo. Os pontos iniciais **entram** na função de perda, com as máscaras nas entradas. Proposta do utilizador, aceite após análise.

### REV-023 — Reorganização do manuscrito em subsecções

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul `#0277BD`, RGB (2, 119, 189). No `.tex`, em `\revtext{rev023}`, só nos títulos novos.
- **O quê:**
  - «Abordagem» passa a ter cinco subsecções: pré-processamento e características; CNN de referência sobre a viagem completa; janelamento com sobreposição; pós-processamento temporal; saída, explicabilidade e ferramentas. A figura do *pipeline* fica logo a seguir à introdução.
  - «Avaliação» passa a ter três subsecções: métricas e estudo de ablação; divisão dos dados e protocolo; avaliação qualitativa e dimensão humana.
  - O texto antigo foi apenas movido e **mantém as cores originais** (REV-020, REV-021). Única alteração de redação no texto movido: retirada a numeração «(1)» a «(5)» e as etiquetas em itálico que passaram a ser títulos.
- **Porquê:** pedido do utilizador, para o manuscrito ser mais simples de ler.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. Compilação sem erros (4 páginas).
- **Validação:** `pdflatex` sem erros. Não foi inspecionado visualmente o PDF.
- **Pendentes:** revisão do resultado pelo utilizador; mais secções, se pretendido.

### REV-024 — Marco 3: sequências, normalização, CNN 1D e testes (sem treino)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Castanho `#6D4C41`, RGB (109, 76, 65). No `.tex`, em `\revtext{rev024}`.
- **O quê:**
  - Código novo em `src/phase1/`: `data.py` (leitura só de treino, validação, sequências por viagem, scaler, aplicação com máscaras, partição interna por ID, DataLoader), `model.py` (CNN 1D), `training.py` (perda, otimizador, passo de época, avaliação diagnóstica), `checks.py` (smoke test), `utils.py` (semente, dispositivo).
  - Decisões do utilizador desta ronda: 7 canais (4 características + 3 máscaras: speed, signed_turn, time_gap); preenchimento a zero **depois** de normalizar; testes com sintéticos mais 3 viagens reais de treino; reorganização do LaTeX (REV-023).
  - Testes novos: `test_sequences`, `test_point_alignment`, `test_access_policy`, `test_model_shapes`, `test_loss_and_gradients`, `test_integration_phase1`.
  - Subsecção «Verificação da implementação» e dois parágrafos na CNN de referência, no `.tex`.
  - Trabalho delegado: `data.py` e testes ligados (Sonnet); `model.py`, `training.py`, `checks.py`, `utils.py` e testes ligados (Haiku). Integração, revisão e teste de integração por mim.
- **Porquê:** passos 1 a 4 do Marco 3. O treino fica para depois, por decisão do utilizador.
- **Ficheiros afetados:** `src/phase1/*`, `tests/*`, `tests/conftest.py`, `latex/proposta_pt.tex`, `docs/05_funcoes_documentos_cnn_viagem_completa.md`, `README.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado** (Abordagem). Compilação sem erros.
- **Validação:** `pytest tests/` → 75 passaram (15 anteriores + 60 novos), 0 falhas, 0 ignorados. Um teste lê 3 viagens reais de treino (17 844 pontos); validação e teste não foram abertos. Não houve treino.
- **Limitações:**
  - Taxa de aprendizagem 1e-3 é um valor provisório, não validado.
  - O smoke test exige gradiente não nulo em todos os tensores; com dados reais pode ter de ser relaxado.
  - Ordenação global só verificada em 3 viagens reais; `validate_training_data` verifica-a sobre toda a base quando for usado no treino completo.
  - Não existem ainda: segmentos, métricas por segmento, `run_phase1`, configuração JSON e guardar/carregar checkpoint.
  - Não se mediu custo em CPU nem memória das 87 viagens.
- **Pendentes:** proporção da partição interna e orçamento de tempo (decisões do utilizador); commit local por autorizar; push por conta do utilizador.

### REV-025 — Secção «Especificação da CNN 1D de referência» na proposta

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Roxo `#6A1B9A`, RGB (106, 27, 154). No `.tex`, em `\revtext{rev025}`.
- **O quê:**
  - Nova secção 5 com sete subsecções: entrada e saída; arquitetura (tabela com canais, *kernel* e parâmetros por camada); porquê estes valores; campo recetivo (fórmula e consequências); função de perda; otimizador e treino; reprodutibilidade.
  - Cada escolha indica o estado: *decidido*, *adotado como valor inicial sem validação* ou *ainda não definido*. Os 21 761 parâmetros (1 152 + 10 304 + 10 272 + 33) vêm de `count_parameters` no código.
  - A justificação de 32/64/32 e *kernel* 5 declara que estes valores são os da arquitetura inicial do protocolo (`docs/02`), **sem pesquisa nem experiência**; o texto dá o raciocínio de desenho e não o apresenta como evidência. A taxa de aprendizagem 1e-3, as épocas, o critério de paragem e a semente do modelo estão declarados como **não definidos**.
  - Correção em REV-023: quatro parágrafos movidos começavam com minúscula depois de retirada a etiqueta; passam a maiúscula (só redação, cores iguais).
- **Porquê:** pedido do utilizador, para o relatório permitir recriar a rede com os mesmos valores.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` sem erros (6 páginas). Páginas 3 inspecionada visualmente; as restantes não.
- **Validação:** compilação. A tabela e os valores foram conferidos com o código (`build_cnn`, `count_parameters`, `receptive_field`).
- **Pendentes:**
  - Decidir taxa de aprendizagem, épocas, critério de paragem, semente do modelo e partição interna antes do treino.
  - Linha ligeiramente larga (11 pt) no parágrafo do campo recetivo; cosmético.
  - Se o utilizador quiser fundamentar 32/64/32 e *kernel* 5, é preciso uma comparação experimental própria (fora do âmbito atual).

### REV-026 — Figura 2: desenho da CNN 1D de referência

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde `#2E7D32`, RGB (46, 125, 50). No `.tex`, a figura inteira (traços, texto e legenda) e a frase de remissão, em `\color{rev026}` / `\revtext{rev026}`.
- **O quê:**
  - Nova figura em TikZ (sem imagens externas), na subsecção «Arquitetura» da secção 5: cadeia entrada 7×N → Conv1D 7→32 → 32→64 → 64→32 (*kernel* 5, ReLU) → cabeça Conv1D 32→1 (*kernel* 1) → *logits* 1×N → σ só na inferência; abaixo, o esquema do campo recetivo (13 pontos de entrada, de i−6 a i+6, para o logit do ponto i).
  - Frase de remissão à Figura 2 no parágrafo da arquitetura.
  - Equação do campo recetivo simplificada (`R = 1 + 3×4 + 0 = 13`) para caber na coluna (mesmo valor e cor REV-025).
- **Porquê:** pedido do utilizador, para visualizar a rede ao lado do esquema do *pipeline* (Figura 1).
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex`+`bibtex` sem erros, sem referências em falta, sem linhas largas (6 páginas). Figura e equação inspecionadas visualmente na página 4.
- **Validação:** valores da figura (canais, *kernel*, 13 pontos) conferidos com a Tabela 1 e o código.
- **Pendentes:** nenhum específico. Nota: o `watch_latex.sh` ativo e compilações manuais em `latex/build/` colidem e corrompem o `.aux`; compilar manualmente em `latex/build/check/`.

### REV-027 — Ensaio curto de ajuste da CNN em 3 viagens de treino

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Lima `#AFB42B`, RGB (175, 180, 43). No `.tex`, em `\revtext{rev027}` (duas frases que corrigem «ainda não houve treino»).
- **O quê:**
  - Pedido do utilizador: tabelas de rótulo vs. previsão e de acertos/erros por classe nas 3 viagens do teste inicial. Como não existiam previsões (REV-024 não treinou nada), o utilizador autorizou, entre três opções, um **ensaio curto de ajuste** só nessas 3 viagens de treino.
  - Novo `scripts/diagnostic_fit_3_trips.py`: 200 épocas (600 passos de Adam), lr 1e-3, seed 42, limiar 0,5, CPU. Scaler ajustado só com estas 3 viagens. Saídas em `results/diagnostic_3trips/` (não versionadas): `predictions.csv`, `tables.json`, `training_history.csv`, `run_manifest.json`.
  - Viagens: `211477000-3`, `211477000-4`, `219001039-2` (17 844 pontos).
  - Correção documental: o LaTeX e o README diziam que não houvera treino; passam a dizer que houve só este ensaio.
- **Resultado (do artefacto, não generalização):** accuracy 95,71 % (17 078 acertos, 766 erros; a classe maioritária daria 73,45 %). Navegação: 4 349 acertos, 388 erros; pesca: 12 729 acertos, 378 erros. Por viagem: 99,09 %, 99,29 % e 90,30 %. Perda por ponto 0,6599 → 0,1058. Treino 12,0 s.
- **Limitações:** treino e previsão nas **mesmas** viagens (sobreajuste); só rótulos 01, 02 e 03 presentes nestas viagens (sem 04 e 05); scaler de 3 viagens; lr, épocas e limiar são escolhas do ensaio, não validadas; o script não tem teste automático.
- **Ficheiros afetados:** `scripts/diagnostic_fit_3_trips.py`, `latex/proposta_pt.tex`, `README.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado** (só a correção; resultados não entram no `.tex`). `pdflatex` sem erros.
- **Validação:** execução do script (14 s) com os artefactos gerados; tabelas lidas dos ficheiros. Validação e teste não abertos.
- **Pendentes:** treino a sério (partição interna, lr, épocas, orçamento); decidir se estes resultados entram no relatório; commit local por autorizar.

### REV-028 — Avaliação do ensaio em 3 outras viagens de treino

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Ciano `#00ACC1`, RGB (0, 172, 193). No `.tex`, em `\revtext{rev028}` (uma frase).
- **O quê:**
  - Pedido do utilizador: voltar a treinar nas 3 viagens e avaliar em **outras** 3 viagens do treino, para a tabela de exemplo.
  - `scripts/diagnostic_fit_3_trips.py` estendido: viagens de ajuste `211477000-3`, `211477000-4`, `219001039-2` (17 844 pontos) e viagens fora da amostra `219001125-3`, `219001149-2`, `219001522-2` (35 290 pontos), as 3 seguintes do manifesto marcadas treino. Scaler ajustado só com as de ajuste. Mesma configuração (200 épocas, lr 1e-3, seed 42, limiar 0,5). Os artefactos de `results/diagnostic_3trips/` foram regenerados; o conjunto de ajuste reproduz os números de REV-027 (perda 0,6599 → 0,1058).
  - Alteração à redação do `.tex` de REV-027: o texto passa a mencionar também esta avaliação.
- **Resultado (dos artefactos):**
  - Ajuste: accuracy 95,71 %.
  - Fora da amostra: accuracy 93,01 % (32 824 acertos, 2 466 erros; maioritária 75,21 %). Navegação: 6 439 acertos, 2 310 erros (sensibilidade 0,736); pesca: 26 385 acertos, 156 erros (sensibilidade 0,994). Por viagem: 86,15 %, 98,28 % e 80,17 %.
- **Limitações:** só treino oficial (não é validação); 3 viagens sem valor estatístico; só 3 viagens de ajuste, um scaler de 3 viagens; configuração não validada; o script não tem teste automático. Viagens fora da amostra incluem os rótulos 04 e 05.
- **Ficheiros afetados:** `scripts/diagnostic_fit_3_trips.py`, `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado** (só qualitativo; sem números). 
- **Validação:** execução do script (cerca de 11 s); tabelas lidas dos artefactos. Validação e teste oficiais não abertos.
- **Pendentes:** treino a sério com partição interna, lr, épocas e orçamento; commit local por autorizar.

### REV-029 — Gráficos e tabelas em imagem do ensaio de 3 viagens

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Castanho-avermelhado `#BF360C`, RGB (191, 54, 12). Só marcador do registo (não houve alteração ao `.tex`).
- **O quê:** pedido do utilizador para ver os resultados em imagem. Novo `scripts/plot_diagnostic_3trips.py`, que lê apenas os artefactos de `results/diagnostic_3trips/` (sem treinar nem abrir os parquet) e gera 6 PNG em `results/diagnostic_3trips/figures/`: curva de perda e accuracy por viagem; matrizes de confusão; sensibilidade, precisão e F1 por classe; rótulo original vs. previsto; linhas temporais das 6 viagens (real, previsto, erro e probabilidade); tabelas resumo, por classe e por viagem. Cores: azul = navegação e laranja = pesca (slots 1 e 2 da paleta de referência); cinza e violeta distinguem ajuste e fora da amostra.
- **Ficheiros afetados:** `scripts/plot_diagnostic_3trips.py`, `PROGRESS.md`, `REVISION_LOG.md`. Imagens não versionadas.
- **Correspondência no LaTeX:** **não aplicável** (as figuras não entram no relatório; decisão pendente).
- **Validação:** execução do script e inspeção visual das 6 imagens; corrigidos 4 defeitos de layout (legendas sobrepostas, rótulo de eixo, espaço vazio nas tabelas). Os números das imagens vêm dos artefactos (percentagens só de apresentação). Sem teste automático do script.
- **Pendentes:** decidir se alguma figura entra no relatório; treino a sério; commit local por autorizar.

### REV-030 — Figuras e subsecção do ensaio preliminar no relatório

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Laranja-âmbar `#FF6F00`, RGB (255, 111, 0). No `.tex`, em `\revtext{rev030}` (títulos, texto e legendas; as imagens em si não levam cor).
- **O quê:**
  - Nova subsecção 7.4 «Ensaio preliminar com poucas viagens» em «Avaliação»: descreve o ensaio (200 épocas, lr 1e-3 não validado, ajuste em 3 viagens, avaliação nessas e noutras 3 de treino), os scripts que o reproduzem, e declara que é um marcador ilustrativo e provisório, sem valor estatístico nem validação oficial.
  - Duas figuras: Figura 3 (matrizes de confusão, ajuste e fora da amostra) e Figura 4 (previsão ao longo das 3 viagens fora da amostra). Ficheiros em `latex/figures/` (`diag3_matrizes_confusao.png`, `diag3_linhas_temporais.png`), cópias das saídas de `scripts/plot_diagnostic_3trips.py`.
  - A impressão de que os erros se concentram nas fronteiras vem da leitura visual e está declarada no texto como **não quantificada**.
  - `scripts/plot_diagnostic_3trips.py`: matriz mais compacta, nova versão `fig5b` (só viagens fora da amostra) e correção de uma variável que gravava um ficheiro `previsto.png` por engano.
- **Porquê:** pedido do utilizador, para ver onde ficam as figuras e o texto dos resultados.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `latex/figures/*`, `scripts/plot_diagnostic_3trips.py`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` sem erros e sem referências em falta (7 páginas). Páginas 5, 6 e 7 inspecionadas.
- **Validação:** compilação e inspeção visual. Os números das figuras vêm dos artefactos do ensaio; o texto não copia números.
- **Limitações:** as figuras são marcadores e serão substituídas pelos resultados do treino completo. As duas figuras flutuantes de largura total ficam em páginas separadas (a Figura 4 sozinha na página 7); a paginação deve ser revista no fim. As PNG em `latex/figures/` não estão ignoradas pelo git e entram no próximo commit.
- **Pendentes:** substituir as figuras pelos resultados reais; quantificar o desfasamento nas fronteiras; commit local por autorizar.

### REV-031 — Figuras do ensaio preliminar passam para um anexo

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul-petróleo `#006064`, RGB (0, 96, 100). No `.tex`, em `\revtext{rev031}` (título e texto novos do anexo e uma frase de remissão).
- **O quê:**
  - Novo Anexo A «Figuras do ensaio preliminar», depois das referências, com a Figura 3 (matrizes de confusão) e a Figura 4 (previsão em 3 viagens não vistas), movidas da subsecção 7.4. Mantêm as legendas em cor REV-030 (texto movido, não recolorido) e passam a `figure*[!t]`.
  - Frase na subsecção 7.4 a remeter para o Anexo A, «para não interromper a leitura do texto».
- **Porquê:** pedido do utilizador, para as figuras grandes não estragarem a leitura do corpo do texto e ficarem seguidas.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` sem erros e sem referências em falta (7 páginas). Páginas 5 a 7 inspecionadas.
- **Validação:** compilação e inspeção visual; as duas figuras ficam juntas na página 7.
- **Pendentes:** substituir as figuras pelos resultados reais; commit local por autorizar.

### REV-032 — Primeira execução de treino da CNN 1D (só treino oficial)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Rosa `#D81B60`, RGB (216, 27, 96). No `.tex`, em `\revtext{rev032}`.
- **O quê:**
  - Decisões aceites pelo utilizador («Podes começar»), segundo a tabela proposta: partição interna de 15 % (13 de 87 viagens, por ID, seed 42, sem estratificar); lr 1e-3, sem procura; máximo de 100 épocas; paragem antecipada na perda por ponto da monitorização interna com paciência 10 e melhor checkpoint; orçamento de 15 minutos; limiar 0,5.
  - Código novo: `src/phase1/artifacts.py` (guardar e carregar checkpoints, só tipos simples), `config.py` (validação; só `stage=development` e ficheiro de treino), `metrics.py` (métricas por classe), `train_model` em `training.py` (paragem antecipada, orçamento, melhor checkpoint); `configs/phase1_run1.json`; `scripts/run_phase1_training.py`; `scripts/plot_phase1_run.py`. Testes novos em `tests/test_checkpoint_and_training_loop.py`.
  - Execução: a base de treino inteira foi validada (87 viagens, 713 854 pontos; ordenação e NaN esperados), a partição interna separou 74 viagens de ajuste (637 422 pontos) e 13 de monitorização (76 432 pontos), e o normalizador foi ajustado só com o ajuste.
  - LaTeX: nova subsecção «Primeira execução de treino» e correção das frases que diziam que não havia treino completo e que lr e épocas não estavam definidos.
- **Resultado (dos artefactos `results/phase1_run1/`):** parou por paragem antecipada após 16 épocas em 39,4 s; melhor época 6 (perda de monitorização 0,1398). Accuracy: ajuste 92,15 %; monitorização 95,00 % (maioritária 74,46 %). Monitorização: navegação sensibilidade 0,875 e precisão 0,925; pesca sensibilidade 0,976 e precisão 0,958. Por viagem de monitorização: de 69,6 % a 99,2 %.
- **Limitações:**
  - A monitorização são 13 viagens do treino, não a validação oficial. A perda de monitorização oscila bastante entre épocas: o «melhor» modelo (época 6) e a paragem são sensíveis a esse ruído, e a perda estava a descer no fim (0,1478 e 0,1532 nas épocas 15 e 16).
  - A accuracy no ajuste (92,15 %) é inferior à da monitorização (95,00 %): a rede parece subajustada.
  - Duas viagens de monitorização (`220006000-3` e `219005909-1`) não superam a regra da classe maioritária.
  - Hiperparâmetros iniciais, não validados. Os scripts não têm teste automático; a lógica nova de treino, checkpoints, configuração e métricas tem 19 testes sintéticos.
  - `class_metrics` existe duas vezes (`phase1/metrics.py` e `scripts/diagnostic_fit_3_trips.py`); não unificado.
- **Ficheiros afetados:** `src/phase1/{artifacts,config,metrics,training}.py`, `configs/phase1_run1.json`, `scripts/run_phase1_training.py`, `scripts/plot_phase1_run.py`, `tests/test_checkpoint_and_training_loop.py`, `latex/proposta_pt.tex`, `docs/05`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` sem erros nem referências em falta (8 páginas). Não foi inspecionado visualmente o PDF desta revisão.
- **Validação:** `pytest tests/` → 94 passaram (75 anteriores e 19 novos), 0 falhas; execução real do treino com checkpoint recarregado do disco para as previsões; figuras inspecionadas. Validação e teste oficiais não foram abertos.
- **Pendentes:** decidir se se repete o treino com paciência maior ou outro lr (o critério atual pode parar cedo); medir o desfasamento e a fragmentação com código; substituir as figuras marcadoras do anexo; commit local por autorizar.

### REV-033 — Fusão e simplificação dos documentos em `docs/`

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Castanho-escuro `#3E2723`, RGB (62, 39, 35). Só no marcador Markdown `[REV-033 | cor #3E2723]` no topo dos quatro documentos; não há alteração ao `.tex`.
- **O quê:**
  - Os oito documentos `docs/00_contexto…`, `00_5_orientacoes…`, `01_preparacao_comum`, `02_cnn_viagem_completa`, `03_cnn_janelamento_sobreposicao`, `04_especificacao_funcoes_preparacao`, `05_funcoes_documentos_cnn_viagem_completa` e `06_funcoes_documentos_cnn_janelamento_sobreposicao` (cerca de 1 900 linhas) passam a quatro: `00_projeto_e_decisoes`, `01_dados_e_preparacao`, `02_cnn_viagem_completa` e `03_cnn_janelamento` (386 linhas). Os sete antigos foram apagados; ficam no histórico do git.
  - Removido o que estava cumprido ou obsoleto: o aviso «Atualização normativa» repetido em seis ficheiros; «Correções obrigatórias aos contratos antigos» e «Estado deste pacote»; as secções de integração com KNIME; o contrato de 25 funções de preparação (`data_io`, `preprocessing`, `trajectory`, `scaling`, `run_preparation`), nunca implementadas como módulos porque a preparação se fez com scripts (REV-019); as dúvidas de unidades já resolvidas.
  - Atualizado ao estado real: nomes das características (`signed_turn_calc_deg`, 7 canais com máscaras), sobreposições prioritárias 0 % e 50 % (REV-002), pós-processamento como ramo separado (Marco 5), tabela de funções do Marco 3 com o que existe, o que está dentro de um script e o que falta, e contratos do Marco 4 marcados como não implementados.
  - Referências corrigidas em `README.md`, `AGENTS.md` §1 (só a frase das leituras iniciais), `handoff.md`, `PROGRESS.md` (secções vivas e artefactos; as entradas datadas ficam como histórico) e nos docstrings de `scripts/check_units_train.py` e `scripts/create_split_manifest.py`.
- **Porquê:** pedido do utilizador, para simplificar e modernizar a documentação em `docs/` depois de várias decisões terem mudado o âmbito e a forma de trabalhar.
- **Ficheiros afetados:** `docs/*`, `README.md`, `AGENTS.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`, `scripts/check_units_train.py`, `scripts/create_split_manifest.py` (só comentários).
- **Correspondência no LaTeX:** **não aplicável**; é só reorganização da documentação Markdown, sem mudança de metodologia, de resultados nem de decisões.
- **Validação:** releitura dos oito documentos antigos contra o código real (`src/phase1/`, `scripts/`, `configs/`, `tests/`) e contra `PROGRESS.md`; procura de referências pendentes aos nomes antigos. Não foram executados testes nem código (só se alteraram comentários e Markdown). Os valores numéricos mantidos nos docs vêm de revisões já registadas (REV-001, REV-003, REV-007, REV-008, REV-017); nenhum cálculo novo.
- **Limitações:** as entradas históricas do `PROGRESS.md` e do `REVISION_LOG.md` continuam a citar `docs/05`, `docs/00_5` e outros nomes antigos; mantêm-se por serem registo do que se fez então. A secção 4 de `docs/02` e o contrato de `docs/03` devem ser revistos quando o Marco 4 começar.
- **Pendentes:** revisão do utilizador; commit local por autorizar.

### REV-034 — Código unificado em `src/ais/` e `pyproject.toml`

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde-lima `#7CB342`, RGB (124, 179, 66). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:**
  - `scripts/` (10 programas) e `src/phase1/` passam a um só pacote `src/ais/`: `ais/phase1/` (biblioteca, sem alterações de lógica) e `ais/cli/` (programas, corridos com `python -m ais.cli.<nome>`). `scripts/watch_latex.sh` (não versionado) foi para `latex/watch_latex.sh`.
  - Novo `pyproject.toml` (metadados mínimos do pacote `ais` e `pythonpath` do pytest). Instalação editável só no venv do projeto, sem dependências novas; as versões continuam em `requirements.txt`.
  - Removidos os `sys.path.insert` dos três programas e o `tests/conftest.py`. Imports `phase1` → `ais.phase1`; raiz do projeto `parents[1]` → `parents[3]`; campos `script` da proveniência e docstrings com os novos caminhos.
  - Documentos vivos atualizados: `README.md`, `AGENTS.md`, `handoff.md`, `docs/*`, secções vivas do `PROGRESS.md`, `.gitignore` (`latex/watch_latex.sh`, `*.egg-info/`).
- **Porquê:** pedido do utilizador: duas pastas de código (`scripts/` e `src/`) sem separação consistente (só 4 dos 10 scripts usavam a biblioteca, via `sys.path`), com a preparação num lado e a modelação no outro.
- **Ficheiros afetados:** `src/ais/**`, `tests/*` (imports e dois caminhos), `pyproject.toml`, `.gitignore`, `latex/watch_latex.sh`, `README.md`, `AGENTS.md`, `handoff.md`, `docs/*`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (organização do código; o `.tex` não cita caminhos de código). Não verificado por compilação.
- **Validação:** `pytest tests/` → 94 passaram; 20 módulos de `ais` importados; `python -m ais.cli.verify_trip_count` executado (123 viagens). Treino, figuras, benchmark e ensaio de 3 viagens **não** foram reexecutados, para não sobrescrever `results/`.
- **Limitações:** a proveniência de artefactos antigos em `results/` continua a registar `scripts/…`; as entradas históricas de `PROGRESS.md` e `REVISION_LOG.md` mantêm os caminhos antigos. `class_metrics` continua duplicada e a lógica de preparação continua dentro de `cli/`.
- **Pendentes:** revisão do utilizador; commit local por autorizar.

### REV-035 — Treino final com todo o treino e números do LaTeX gerados por código

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Violeta `#6200EA`, RGB (98, 0, 234). No `.tex`, em `\revtext{rev035}` e `\rv{...}`.
- **O quê:**
  - Treino final da CNN 1D (viagem completa, sem janelas) com **as 87 viagens do treino oficial** e sem monitorização interna (pedido do utilizador): `configs/phase1_final.json` (seed 42, Adam lr 1e-3, máx. 100 épocas, **paciência 30**, orçamento 15 min, limiar 0,5). Sem viagens de fora, a paragem antecipada e o melhor modelo usam a perda por ponto avaliada sobre o próprio treino (interpretação minha da instrução «paciência 30 e 0 % de monitorização»; ver Limitações).
  - Código: `internal_monitor_fraction` aceita 0 em `config.py`; `train_model` suporta monitor vazio (`stop_criterion`); `run_phase1_training` trata esse caso e grava `predictions_train.csv`. Novo `src/ais/cli/build_final_results.py`: lê só artefactos já gerados, confirma por hash que os sumários da preparação correspondem à base de treino e ao manifesto, e escreve `results/phase1_final/final_results.json` (fonte única), `latex/generated/resultados.tex` (macros `\res...`) e `latex/figures/final_{perda,matriz,viagens}.png`. Testes novos: configuração com 0, treino sem monitor, formatação dos números.
  - LaTeX: a subsecção «Primeira execução de treino» (REV-032) passa a «Treino final e resultados no treino», com tabela e três figuras; removidos o ensaio de 3 viagens (REV-027, REV-028, REV-030) e o Anexo A (REV-031). Números do texto que vêm de código (viagens e linhas, parâmetros, campo recetivo, versão do PyTorch, coincidência com os originais, rumo, configuração e resultados do treino) passam a macros. Referências a `phase1_run1` e à «primeira execução» corrigidas.
- **Resultado (de `results/phase1_final/final_results.json`):** terminou ao atingir o **máximo de 100 épocas**, sem disparar a paragem antecipada, em cerca de 361 s; melhor época 95; accuracy no treino 94,6 % contra 75,4 % da classe maioritária; 1 das 87 viagens (`219429000-2`) não supera a regra da classe maioritária da viagem. Os valores completos e a proveniência estão no ficheiro.
- **Limitações:**
  - As métricas são medidas **nas mesmas viagens que ajustaram a rede**: são ajuste, não generalização. Validação e teste oficiais não foram abertos.
  - A rede não convergiu no sentido do critério: a melhor época é a 95 de 100 e a perda ainda variava no fim. Mais épocas (com orçamento maior) podem melhorar o ajuste; é decisão do utilizador.
  - A instrução «paciência 30 com 0 % de monitorização» não define sozinha o critério; usei a perda no treino. A monitorização com os 15 % reservados fica para a etapa de validação, que só se abre com autorização explícita.
  - Os sumários da preparação (`results/clean_*`, `anomalies_train`) são de 2026-11-23, verificados por hash, mas não foram regenerados nesta revisão.
  - Os programas do ensaio (`diagnostic_fit_3_trips`, `plot_diagnostic_3trips`), as PNG `latex/figures/diag3_*` e `results/phase1_run1/` ficam no repositório/disco, já sem uso no texto.
- **Ficheiros afetados:** `src/ais/phase1/{config,training}.py`, `src/ais/cli/{run_phase1_training,build_final_results}.py`, `configs/phase1_final.json`, `tests/test_checkpoint_and_training_loop.py`, `tests/test_final_results_format.py`, `latex/proposta_pt.tex`, `latex/generated/resultados.tex`, `latex/figures/final_*.png`, `PROGRESS.md`, `REVISION_LOG.md`, `handoff.md`, `docs/02_cnn_viagem_completa.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` + `bibtex` sem erros nem referências em falta (7 páginas); páginas 5 e 6 inspecionadas visualmente.
- **Validação:** `pytest tests/` → 99 passaram (94 anteriores, mais 5 novos); treino real com checkpoint recarregado do disco para as previsões; verificação por hash da base de treino e do manifesto; figuras e PDF inspecionados.
- **Pendentes:** decidir se se treina mais tempo (aumentar épocas/orçamento); validação e teste só com autorização; commit local por autorizar; remover os restos do ensaio, se o utilizador quiser.

### REV-036 — Papéis dos conjuntos reservados: `test` seleciona, `validation` mede no fim

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde `#00C853`, RGB (0, 200, 83). No `.tex`, em `\revtext{rev036}`.
- **O quê:** por decisão do utilizador, os papéis dos conjuntos reservados ficam **trocados face ao habitual**: o conjunto `test` (18 viagens) é o de **seleção** (número de épocas, limiar, se treinar mais compensa, escolha entre variantes) e o conjunto `validation` (18 viagens) é a **medição final**, aberta **uma só vez** com o modelo e o protocolo congelados. Os nomes dos ficheiros e do manifesto não mudam (renomear mudaria os hashes). Os marcos 6 e 7 e as etapas B e C foram reescritos em conformidade.
- **Porquê:** pedido do utilizador; a regra anterior (validação seleciona, teste mede) estava escrita no `AGENTS.md`, em `docs/00` e no LaTeX.
- **Ficheiros afetados:** `AGENTS.md` §3 (única regra alterada; nota no padrão de «Papéis dos conjuntos reservados»), `docs/00_projeto_e_decisoes.md`, `docs/02_cnn_viagem_completa.md`, `docs/03_cnn_janelamento.md`, `handoff.md`, `latex/proposta_pt.tex` (subsecção «Divisão dos dados e protocolo» e a frase final do treino), `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` + `bibtex` sem erros nem referências em falta (7 páginas). Não foi inspecionado visualmente o PDF desta revisão.
- **Validação:** revisão manual e procura de contradições nos documentos. Nada foi executado nem aberto: nem o `test` nem o `validation` foram lidos além do que já constava (REV-015).
- **Limitações:** o código e os comentários só falam genericamente em «validação/teste» (recusa de ambos no desenvolvimento) e continuam corretos. Resultados no `test` serão otimistas por terem servido para escolher; o número final da proposta será o do `validation`. O `test` tem menos pontos (103 409) do que o `validation` (209 016), o que torna a seleção mais ruidosa. Esta revisão **não é autorização** para abrir nenhum dos conjuntos.
- **Pendentes:** autorização explícita para abrir o `test` (com âmbito e critérios declarados), programa de avaliação reservada com registo de acesso, decisão sobre treinar mais, commit local por autorizar.

### REV-037 — Plano atualizado: segmentos no início do Marco 4 e medição final só no fim

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Âmbar `#FFAB00`, RGB (255, 171, 0). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** por decisão do utilizador, as métricas por segmento não entram na baseline: ficam para o **início do Marco 4**, como ferramenta de medição (extrair segmentos sem suavizar, fragmentação, erro de fronteira), distinta do pós-processamento, que só avança no Marco 5 se o Marco 4 mostrar benefício da sobreposição. A medição final no `validation` passa a ser **uma só vez, no fim, com todas as variantes congeladas** (e não já para a baseline). `docs/00` §4 reescrito em conformidade.
- **Porquê:** a prova de que a sobreposição ajuda é sobre fronteiras e fragmentação (RQ1), e abrir o `validation` já para a baseline obrigaria a reabri-lo depois.
- **Ficheiros afetados:** `docs/00_projeto_e_decisoes.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (plano; sem mudança de metodologia descrita no `.tex`).
- **Validação:** revisão manual. Nada foi aberto nem executado.
- **Pendentes:** nenhum além dos de REV-038 e REV-039.

### REV-038 — Acesso reservado, seleção no `test` e baseline congelada

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Índigo `#304FFE`, RGB (48, 79, 254). Só marcador do registo.
- **O quê:**
  - Código novo: `ais/phase1/reserved.py` (autorização, protocolo, registo de acessos em `results/access_log.jsonl`, uma só ronda, `validation` recusado sem autorização própria e execução congelada, só uma abertura), `selection.py` (época pela menor perda por ponto; limiar da grelha 0,05 a 0,95 pelo F1 médio), `inference.py` (a inferência saiu do script de treino), e os programas `select_on_test` e `freeze_baseline`. `train_model` e a configuração passam a aceitar um checkpoint por época (`checkpoint_every_epoch`).
  - Antes de abrir qualquer conjunto: protocolo declarado (`configs/selection_protocol.json`) e autorização (`configs/authorizations/test_selection.json`, com a citação literal do utilizador, o âmbito `test`, finalidade seleção e 1 ronda).
  - Treino de seleção (`configs/phase1_select.json`): só treino (87 viagens), 300 épocas, paragem antecipada desativada (a escolha da época passou para o `test`), um checkpoint por época; 1164 s.
  - Seleção no `test` (uma ronda, 18 viagens, 103 409 pontos): **época 162 de 300**, **limiar 0,65**. Resultados em `results/phase1_select/selection_test.json`; baseline congelada em `results/baseline_frozen/` (hash do checkpoint conferido).
- **Resultado (de `selection_test.json`):** no `test`, com o limiar escolhido, accuracy 94,7 % contra 61,2 % da classe maioritária; navegação sensibilidade 0,971, precisão 0,900, F1 0,934; pesca sensibilidade 0,931, precisão 0,981, F1 0,955. **Otimistas**, por terem servido a escolher.
- **Limitações:**
  - A perda no `test` oscila muito entre épocas (0,18 na época 162; 0,30 na 200; a época 52 empata com a 162). O mínimo escolhido é estreito, pelo que a escolha pode ter seguido ruído, e a seleção usa só 18 viagens. A ronda era uma só, por isso não se repetiu. Decisão do utilizador pendente.
  - A distribuição de classes do `test` (61 % de pesca) difere do treino (75 %).
  - O `test` foi aberto uma vez, sob autorização escrita a partir da instrução do utilizador («Concordo com tudo o que disseste… podes parar»); o utilizador pode considerar a autorização demasiado implícita.
  - O mecanismo de acesso é uma salvaguarda do código, não impede quem tenha acesso ao disco de ler os ficheiros.
  - **O `validation` não foi aberto.**
- **Ficheiros afetados:** `src/ais/phase1/{reserved,selection,inference,config,training}.py`, `src/ais/cli/{select_on_test,freeze_baseline,run_phase1_training}.py`, `configs/{phase1_select,selection_protocol}.json`, `configs/authorizations/test_selection.json`, `tests/{test_reserved_access,test_checkpoint_and_training_loop}.py`, `docs/00`, `docs/02`, `README.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **pendente**. O `.tex` ainda descreve o treino de 100 épocas e métricas no treino (REV-035) e não menciona a seleção no `test`, a baseline congelada nem os navios partilhados; falta decidir o que apresentar, face ao ruído da seleção.
- **Validação:** `pytest tests/` → 145 passaram (política de acesso, uma só ronda, recusa do `validation`, protocolo e finalidade, ficheiro errado, ids fora do conjunto, checkpoint escolhido, congelação com deteção de alteração); execução real da seleção e da congelação com verificação do hash.
- **Pendentes:** decisão sobre o ruído da seleção; atualizar o LaTeX; commit local por autorizar.

### REV-039 — Métricas por segmento e navios partilhados (subagentes)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Verde-água `#1DE9B6`, RGB (29, 233, 182). Só marcador do registo.
- **O quê:**
  - `ais/phase1/segments.py` e `ais/cli/segment_metrics.py` (subagente Sonnet): extração de segmentos **sem suavizar**, IoU temporal em segundos com intervalo meio-aberto, emparelhamento um-para-um guloso com IoU ≥ 0,5, precisão/sensibilidade/F1 por segmento, erro de fronteira com sinal e fragmentação; agregação micro; divisões por zero dão `None`.
  - `ais/cli/count_shared_vessels.py` (subagente Haiku): lê só o manifesto. Resultado: 9 das 18 viagens de `validation` e 8 das 18 de `test` têm navio presente no treino; 2 navios partilhados entre `validation` e `test` (`results/shared_vessels/summary.json`).
  - Revistos por mim: li `segments.py`, conferi à mão o exemplo de 34 pontos (2 referências, 3 previstos, 2 pares, F1 0,8, fragmentação 1,5, erros de início 0 e 2 s, de fim −5 e 0 s), recalculei as contagens dos navios com lógica independente e reimplementei os segmentos com loops puros: sobre as previsões do **treino** da execução de 100 épocas dá o mesmo que a ferramenta (pesca: 88 referências, 1 459 previstos, 59 pares).
- **Porquê:** plano aprovado (REV-037); a prova do Marco 4 precisa destas medidas.
- **Ficheiros afetados:** `src/ais/phase1/segments.py`, `src/ais/cli/{segment_metrics,count_shared_vessels}.py`, `tests/{test_segments_and_metrics,test_count_shared_vessels}.py`, `docs/02`, `README.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **pendente** (as definições de segmento e os navios partilhados ainda não estão no texto).
- **Validação:** `pytest tests/` → 145 passaram (24 de segmentos e 11 dos navios, sintéticos). Só treino e manifesto foram lidos.
- **Limitações:** as métricas por segmento **não foram calculadas sobre a baseline congelada** (precisa de autorização, por usar o `test`); o teste de fumo foi só sobre previsões do treino de outra execução e serve para validar a ferramenta, não como resultado. Os subagentes não atualizaram os registos (limitados a poucos ficheiros).
- **Pendentes:** commit local por autorizar; medição por segmento da baseline no Marco 4.

### REV-040 — LaTeX atualizado com a baseline congelada (300 épocas, seleção no `test`)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Castanho-avermelhado `#7F0000`, RGB (127, 0, 0). No `.tex`, em `\revtext{rev040}` e na cor da tabela.
- **O quê:**
  - `src/ais/cli/build_final_results.py` reescrito: parte da baseline congelada (`results/baseline_frozen/`) e do treino de seleção (`results/phase1_select/`). Confirma por hash a coerência do manifesto, dos sumários, do checkpoint e da seleção, e que o `validation` nunca foi aberto e o `test` só uma vez (`access_log.jsonl`). Avalia a baseline nas 87 viagens de treino (permitido) e lê os números do `test` de `selection_test.json`, sem abrir o parquet do `test`. Escreve `results/baseline_frozen/final_results.json`, `latex/generated/resultados.tex` e `latex/figures/final_{perda,matriz,viagens}.png`.
  - LaTeX: a subsecção do treino passa a «Treino, seleção e resultados»: 300 épocas sem paragem antecipada, escolha da época e do limiar no `test` com critérios declarados antes, tabela por classe com treino e teste, matrizes de confusão (treino e teste), perda por época (treino e teste) e exatidão por viagem de teste. Frases sobre 100 épocas, paragem antecipada, `phase1_final.json` e «validação e teste não foram abertos» corrigidas (o `test` serviu para escolher; o `validation` não foi aberto). Substitui o texto e as figuras de REV-035.
  - Por decisão do utilizador, **não** se acrescentou ao texto nada sobre navios partilhados entre conjuntos; a frase já existente (não afirmar generalização para navios inéditos) mantém-se.
- **Porquê:** pedido do utilizador: valores recentes, calculados por código e consistentes com a baseline congelada, em vez dos do treino de 100 épocas.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `latex/generated/resultados.tex`, `latex/figures/final_*.png`, `src/ais/cli/build_final_results.py`, `docs/02_cnn_viagem_completa.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` + `bibtex` sem erros nem referências em falta (7 páginas); páginas 5 e 6 inspecionadas. Dois avisos de «overfull» pequenos (5,8 e 16 pt). Sem macros indefinidas.
- **Validação:** `build_final_results` executado com as verificações de proveniência a passar; o registo de acessos manteve 2 entradas (a geração não abriu nenhum conjunto); figuras e PDF inspecionados. `pytest tests/` → 145 passaram depois da revisão (o gerador só tem teste das funções de formatação).
- **Limitações:**
  - Os resultados do `test` são **otimistas** (esse conjunto serviu para escolher); o texto di-lo. A perda no `test` oscila muito entre épocas e o texto também o refere.
  - A medição final no `validation` ainda não existe. As métricas por segmento ainda não estão no texto.
  - O gerador não tem teste automático além das funções de formatação.
- **Pendentes:** decisão do utilizador sobre o ruído da seleção; commit local por autorizar; Marco 4.

### REV-041 — Baseline fechada; CNN de referência única e secção de Resultados

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Vermelho vivo `#FF1744`, RGB (255, 23, 68). No `.tex`, em `\revtext{rev041}`.
- **O quê:**
  - Decisão do utilizador: a CNN 1D sobre a viagem completa fica **fechada** como está (época 162, limiar 0,65), e passa a ser a CNN de referência; só se volta a ela na comparação com as janelas e na escolha final. Marco 4: a mesma CNN sobre janelas, com L = 64 pontos e sobreposição de 0 % (controlo) e 50 %, e depois testar outros L.
  - LaTeX: a subsecção 4.2 passa a «CNN de referência» (curta: é a mesma rede nas duas experiências, porque se escolheu esta referência, entrada) e deixa de repetir a arquitetura, a perda e o treino, que ficam só na Secção 5. A Secção 5 passa a valer para a viagem completa e para as janelas (entrada, figura, perda e lote). A subsecção 4.4 (janelamento) fica definida: L = 64, 0 % e 50 %, média por ponto, preenchimento ignorado, o que está por decidir e que ainda não foi implementado. Nova Secção 8 «Resultados»: 8.1 «CNN de referência sobre a viagem completa» (movida da Secção 5, com a nota de que está fechada) e 8.2 «CNN de referência com janelamento» (marcador: ainda não feito). Objetivo 2 e esquema do pipeline dizem «a mesma rede».
  - `docs/00` (marcos 3 e 4), `docs/03` (L = 64 e baseline fechada), README e handoff atualizados.
- **Porquê:** pedido do utilizador: um só texto da CNN de referência (sem duplicação entre 4.2 e 5), resultados separados por experiência e a baseline como termo de comparação.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `docs/00_projeto_e_decisoes.md`, `docs/03_cnn_janelamento.md`, `README.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` + `bibtex` sem erros nem referências em falta (8 páginas); páginas 3 e 7 inspecionadas. Dois avisos de overfull pequenos (5,8 e 16 pt).
- **Validação:** compilação e inspeção visual. Nenhum número novo: os resultados continuam a vir das macros geradas (REV-040). Código e testes não foram alterados.
- **Limitações:** o texto das secções 1, 2, 3 (objetivos), 6 e 7, o resumo e o título não foram revistos nesta revisão (ver lista em PROGRESS); o resumo, os objetivos e a Avaliação ainda citam HMM e Wu et al. como comparações e as quatro taxas de sobreposição, embora o âmbito atual os deixe de fora (REV-006, REV-002).
- **Pendentes:** decidir o que fazer com essas passagens; decisões do Marco 4 (sobreposição no treino/inferência, orçamento, autorização para medir a baseline por segmento); commit local por autorizar.

### REV-042 — HMM e Wu et al. deixam de ser comparações no LaTeX

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Azul-marinho `#0A3D62`, RGB (10, 61, 98). No `.tex`, em `\revtext{rev042}`.
- **O quê:** por decisão já registada (REV-006: HMM e Wu et al. fora por agora) e a pedido do utilizador, o texto deixa de os apresentar como comparações. Resumo: a avaliação compara a CNN sobre a viagem completa com a CNN sobre janelas sobrepostas. Objetivo 2: a CNN sobre a viagem completa é a referência com que se compara a das janelas (removido «Como baselines, Wu et al. e um HMM»). Critérios de sucesso (objetivos): efeito das componentes face à CNN de referência, e já não face a «baselines». Avaliação 7.1: compara a CNN sobre janelas com a CNN de referência. Pós-processamento (4.5): deixa de dar o HMM como exemplo; passa a votação por vizinhança, com unidade e largura por definir (conforme o `docs/00`, Marco 5).
- **O que se manteve:** a Contexto continua a citar os HMM (Peel e Good, Vermard et al.) como história do problema e o Wu et al. (2022) como trabalho de referência na literatura, incluindo a frase «a referência central deste projeto» e a de posicionamento face ao Wu et al.; são literatura, não comparação.
- **Porquê:** o texto contradizia o âmbito atual.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`, `handoff.md`.
- **Correspondência no LaTeX:** **atualizado**. `pdflatex` + `bibtex` sem erros nem referências em falta (8 páginas); página 1 inspecionada. Os termos HMM e Wu só restam na Contexto e na bibliografia.
- **Validação:** compilação, inspeção visual e procura por HMM, Wu e «baseline» no PDF. Nenhum código nem número alterado.
- **Limitações:** continuam por resolver as outras passagens da lista de REV-041: as quatro taxas de sobreposição e a ablação (7.1), a explicabilidade, calibração e *dashboard* (resumo, objetivo 5, 4.6, 7.3), o texto a vermelho «human-on-the-loop» e a Secção 6 no futuro. A expressão «referência central» (Wu et al.) pode confundir-se com «CNN de referência».
- **Pendentes:** decidir essas passagens; commit local por autorizar.

### REV-043 — Texto estável do LaTeX passa a preto (cor definitiva)

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** nenhuma nova: o texto que o utilizador e eu consideramos estável passa a **preto**; o que ainda pode mudar mantém a cor da sua revisão. Por instrução expressa do utilizador («o que já não vai ser modificado, mete como cor definitiva a preto»).
- **O quê:**
  - **A preto (estável):** objetivos 1 e 2 e os critérios de sucesso; 4.1 Pré-processamento; 4.2 CNN de referência; 4.3 Verificação da implementação (exceto a última frase); Secção 5 (especificação da CNN) exceto as partes de janelas; Secção 6 (tratamento dos dados); 7.2 Divisão dos dados e protocolo; 8.1 Resultados da CNN de referência sobre a viagem completa (texto, tabela e legendas).
  - **Mantém a cor (pode mudar):** o esquema do pipeline (Figura 1); 4.4 Janelamento (rev041); 4.5 Pós-processamento (rev021, rev042); 4.6 Saída, explicabilidade e ferramentas (rev021); a frase final da 4.3 sobre o conjunto de validação (rev040, deixa de ser verdade quando o `validation` for aberto); as partes de janelas da Secção 5 (entrada e saída, perda, otimizador, figura e frase inicial, rev041); 7.1 e 7.3 (títulos rev023 e a frase da 7.1, rev042); o resumo (frase rev042); a Secção 8 (título e introdução) e 8.2 (rev041).
  - Números gerados (`\rv`) deixam de ter cor própria: herdam a do texto que os rodeia. A figura da CNN passa a cinzentos neutros em vez do verde de rev026.
- **Porquê:** pedido do utilizador, para distinguir o que está fechado do que ainda se vai rever.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`, `handoff.md`.
- **Correspondência no LaTeX:** **atualizado** (só cores). `pdflatex` + `bibtex` sem erros nem referências em falta (8 páginas). **Verificação de conteúdo:** compilei a versão anterior e a nova e comparei o texto extraído dos dois PDFs: igual (as 6 linhas de diferença são só a posição da numeração de linhas). Páginas 3 e 6 inspecionadas.
- **Validação:** comparação de texto antes e depois e inspeção visual. Nenhum código nem número alterado.
- **Limitações:** a classificação «estável» é minha; o utilizador não leu em pormenor as subsecções 5.3 a 5.6 nem a 6.1 depois das alterações, por isso a preto não significa «revisto». O texto original sem cor (por exemplo, as quatro taxas de sobreposição e a ablação na 7.1) continua a preto sem estar fechado; fica na lista de pendentes. As cores antigas continuam definidas no preâmbulo, sem uso.
- **Pendentes:** passagens abertas de REV-041 e REV-042; decisões do Marco 4.

### REV-044 — Handoff reescrito e documentos alinhados

- **Data:** 2026-11-23 (hora não registada).
- **Cor:** Cinzento `#9E9E9E`, RGB (158, 158, 158). Só marcador do registo e dos documentos; não há alteração ao `.tex`.
- **O quê:**
  - `handoff.md` reescrito de raiz para outra sessão: data, como retomar, objetivo, estado (marcos, baseline, conjuntos reservados, testes, LaTeX, git), decisões vigentes, ficheiros principais, comandos, resultados e ensaios, o que falhou, próximos passos, regras e preferências do utilizador. Corrigidas as incoerências do anterior (estado do git, duas linhas de push, lista partida, 7 páginas em vez de 8).
  - `PROGRESS.md`: estado, decisões, pendências e artefactos passam para o topo e foram atualizados; removidos os blocos antigos a meio do histórico (pendentes por marco, pendências e tabela de artefactos, com itens como «Marco 3 em curso», `scripts/` e «código ainda não criado»). As entradas datadas ficam como estavam.
  - `README.md` reescrito: estado, estrutura, ambiente e tabela de todos os programas.
  - `docs/00` (marco 4 «por começar»), `docs/02` (§3 passa a descrever o treino da baseline; apagadas a descrição da execução com monitorização, as linhas «Por fazer» substituídas e a referência ao ensaio retirado; §6 passa a «Marco 3: fechado») e `docs/03` (janelamento por implementar, mas a ferramenta de segmentos existe; fluxo final alinhado com os papéis dos conjuntos).
- **O que se eliminou dos `docs/`:** só passagens já feitas ou obsoletas (acima). Nenhum dos quatro ficheiros ficou inteiramente por apagar: todos têm conteúdo ainda em uso, incluindo o `docs/03` (Marco 4, por fazer).
- **Porquê:** pedido do utilizador: um handoff para outra sessão e todos os ficheiros coerentes entre si.
- **Ficheiros afetados:** `handoff.md`, `PROGRESS.md`, `README.md`, `docs/00_projeto_e_decisoes.md`, `docs/02_cnn_viagem_completa.md`, `docs/03_cnn_janelamento.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (documentação Markdown; o `.tex` não foi alterado).
- **Validação:** releitura de todos os documentos e procura de contradições (estado dos marcos, contagem de testes, caminhos, números de REV, configurações); os números citados no handoff vêm de `results/baseline_frozen/final_results.json`; `pytest tests/` → 145 passaram. Código e LaTeX não foram alterados.
- **Limitações:** as entradas históricas do `PROGRESS.md` e do `REVISION_LOG.md` mantêm caminhos e estados antigos (`scripts/`, «em curso»), por serem registo. Os commits desta revisão foram enviados em `d1f30e0..1bc3d8c`, com autorização do utilizador.
- **Pendentes:** as pendências abertas do topo do `PROGRESS.md`.

### REV-045 — Handoff com data e hora da escrita e da última validação

- **Data:** 2026-11-23 19:42 WET.
- **Cor:** Taupe `#BCAAA4`, RGB (188, 170, 164). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** por pedido do utilizador, o `handoff.md` passa a indicar sempre a data e a hora (fuso WET, igual a UTC em novembro) da atualização e da última validação. Acrescentados: uma tabela «Última validação» (testes, compilação do LaTeX, estado do git, geração dos números da baseline, congelação, seleção no `test` e confirmação de que o `validation` não foi aberto, cada uma com a sua hora) e a cronologia dos últimos commits com data e hora, gerada a partir do `git log`. Regra nova em `AGENTS.md` §5 e no handoff: horas obtidas com `date`, nunca estimadas.
- **Porquê:** para o utilizador e o próximo agente saberem o que foi verificado e a que horas; o que mudar depois dessas horas não está validado pelo handoff.
- **Ficheiros afetados:** `AGENTS.md` (uma regra), `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** `pytest tests/` → 145 passaram e `pdflatex` + `bibtex` → 8 páginas, 0 erros, às 19:41 WET (as horas da tabela são as medidas nessas execuções); horas da baseline, da congelação e da seleção lidas dos ficheiros de resultados e do `access_log`.
- **Limitações:** a tabela fica desatualizada assim que algo mudar; o handoff diz-o. As horas anteriores a esta revisão não foram registadas nos documentos, por isso a cronologia só cobre os commits.
- **Pendentes:** nenhum.

### REV-046 — Janelamento implementado, J0 e J50 treinadas

- **Data:** 2026-11-23, até às 23:34 WET (código e testes até às 23:08; treinos 22:58–23:28; commits `9896021`, `2d0ca50`, `5abf3ff`).
- **Cor:** Azul-céu `#00B0FF`, RGB (0, 176, 255). (`#E65100` e `#AD1457`, escolhidas primeiro, já eram as de REV-011 e REV-007 e foram trocadas antes de qualquer commit com cor. A paleta está cheia: o ID é a referência permanente.)
- **O quê:**
  - `src/ais/phase1/windows.py`: passo, inícios das janelas, `WindowSet` (extração sob pedido, cobertura, tabela janela↔ponto), perda mascarada, época de treino, inferência e reconstrução por média das probabilidades. `FullTripCNN.forward` aceita uma máscara opcional (sem ela, a baseline não muda).
  - `src/ais/cli/run_window_training.py` e `configs/windows_j0.json` (0 %) e `configs/windows_j50.json` (50 %): mesma CNN, seed 42, Adam lr 1e-3, 300 épocas, um checkpoint por época, lote de 32 janelas, L = 64, normalizador igual ao da baseline (verificado), 45 minutos de limite.
  - Treinos: J0 em 9,8 min (11 201 janelas, 351 passos por época, 105 300 passos) e J50 em 21,3 min (22 265 janelas, 696 passos por época, 208 800 passos), ambos completos.
  - Decisões do utilizador registadas: a mesma sobreposição no treino e na inferência; mesmos valores da baseline (sem aumentar épocas); a última janela fica mais curta, sem pontos falsos; os intervalos de tempo dentro de uma viagem não cortam a sequência (como na baseline); lote de 32 igual nas duas variantes; ficam fora do projeto treinar com J0 e prever com J50, as sobreposições de 25 % e 75 % e outros L.
  - `docs/03` reescrito com as decisões e os contratos tal como implementados.
- **Porquê:** Marco 4 (RQ1), a pedido do utilizador.
- **Ficheiros afetados:** `src/ais/phase1/windows.py`, `src/ais/phase1/model.py`, `src/ais/cli/run_window_training.py`, `configs/windows_j0.json`, `configs/windows_j50.json`, `tests/test_windows.py`, `docs/03_cnn_janelamento.md`.
- **Correspondência no LaTeX:** **atualizado** (4.4, entrada e saída, perda, otimizador e reprodutibilidade da Secção 5), com a cor desta revisão.
- **Validação:** 31 testes sintéticos de janelas (equivalência do lote com enchimento e da janela isolada, cobertura, reconstrução com valores conhecidos, perda mascarada, reprodutibilidade); suite completa: 181 passaram. Revisão independente (subagente Opus, só leitura) sem erros graves; as melhorias que sugeriu foram aplicadas depois do arranque do J50, sem efeito numérico (o enchimento do lote já era zero).
- **Limitações:** J50 faz cerca do dobro dos passos de J0 no mesmo número de épocas; o lote (32 janelas) difere do da baseline (uma viagem por passo); uma só semente; os checkpoints não guardam o otimizador. O `docs/03` ainda cita, como no desenho inicial, módulos que foram agrupados em `windows.py`.
- **Pendentes:** os de REV-047 e REV-048.

### REV-047 — Seleção de J0 e J50 no `test`, resultados e secções 8.2 a 8.4

- **Data:** 2026-11-23, 23:28 a 23:34 WET (abertura do `test` às 23:28:19 WET; `selection_done` às 23:29:54; commit `867f8d8`).
- **Cor:** Violeta escuro `#4A148C`, RGB (74, 20, 140). (`#AD1457` foi trocada por já ser a de REV-007.)
- **O quê:**
  - Autorização nova `configs/authorizations/test_selection_windows.json` (uma abertura do `test`) e protocolo novo `configs/selection_protocol_windows.json` (`selecao_janelas_v1`), declarados antes de abrir. Os ficheiros da baseline não se alteraram.
  - `src/ais/cli/select_windows_on_test.py`: **uma só abertura** avaliou as 600 épocas candidatas, escolheu época e limiar de J0 e de J50, mediu por ponto e por segmento (IoU 0,5, sem suavizar) a baseline congelada, J0 e J50, e congelou J0 e J50 (`results/windows_j0_frozen`, `results/windows_j50_frozen`). Os critérios são os da baseline, aplicados às probabilidades reconstruídas.
  - Resultado: **J0 época 8, limiar 0,60; J50 época 4, limiar 0,75.** Exatidão por ponto no `test`: referência 94,7 %, J0 93,5 %, J50 93,8 % (regra da classe maioritária: 61,2 %); J0 supera a referência em 7 das 18 viagens e J50 em 5. Por segmento, a pesca tem 18 segmentos reais e 358, 377 e 303 previstos (referência, J0, J50), com F1 de segmentos de cerca de 0,03 nas três; a razão de fragmentação na pesca é 19,9, 20,9 e 16,8, e na navegação 10,4, 11,0 e 8,8. A perda no `test` sobe com as épocas (máximos de 0,79 e 0,93 desde a época 100), o que é compatível com ajuste excessivo e explica as épocas escolhidas.
  - `src/ais/cli/build_window_results.py`: `results/windows_final/final_results_windows.json`, `latex/generated/resultados_janelas.tex` e 7 figuras `latex/figures/janelas_*.png`. `build_final_results` passou a contar a abertura do `test` por autorização.
  - Secções 8.2 (J0), 8.3 (J50) e nova 8.4 (comparação e resposta à RQ1).
- **Porquê:** pedido do utilizador: treinar J0 e J50, fechá-las, medi-las no `test` e apresentar os resultados como os da referência.
- **Ficheiros afetados:** `configs/selection_protocol_windows.json`, `configs/authorizations/test_selection_windows.json`, `src/ais/cli/select_windows_on_test.py`, `src/ais/cli/build_window_results.py`, `src/ais/cli/build_final_results.py`, `src/ais/cli/freeze_baseline.py` (parâmetro `label`), `tests/test_select_windows.py`, `latex/proposta_pt.tex`, `latex/generated/resultados_janelas.tex`, `latex/figures/janelas_*.png`.
- **Correspondência no LaTeX:** **atualizado**; `pdflatex` + `bibtex` sem erros, 11 páginas (limite de 15), 0 referências indefinidas, páginas 9 e 10 inspecionadas; 2 caixas largas que já existiam.
- **Validação:** 5 testes sintéticos de ponta a ponta da seleção (uma só abertura, segunda recusada, bloqueio antes de abrir se o treino estiver incompleto, faltarem checkpoints ou a baseline não conferir). Verificações de proveniência no `final_results_windows.json`: `test` aberto uma vez por autorização (duas no total), `validation` nunca aberto, hashes dos checkpoints e das seleções coincidem, normalizador igual ao da baseline. As previsões da baseline recalculadas na abertura coincidem com as da seleção anterior.
- **Limitações:** os resultados do `test` são **otimistas** (serviram a escolher, para as três variantes, com o mesmo critério). As épocas escolhidas são muito cedo e a baseline foi escolhida bem mais tarde: parte da diferença pode vir do critério e não do janelamento. Lote e passos diferem. Uma semente e 18 viagens. O F1 de segmentos de pesca é baixo por a segmentação estar muito fragmentada e por cada viagem ter em geral um só segmento de pesca. O `test` foi aberto mais uma vez (duas aberturas no total): fica registado em `results/access_log.jsonl`.
- **Pendentes:** decisão do utilizador sobre o critério de seleção (ver `PROGRESS.md`); Marco 5; Marcos 6 e 7.

### REV-048 — Restante texto do LaTeX atualizado ao estado real

- **Data:** 2026-11-23, 23:30 a 23:34 WET (commit `867f8d8`).
- **Cor:** Verde-floresta `#1B5E20`, RGB (27, 94, 32). (`#827717`, escolhida primeiro, era demasiado próxima de `#808000`, a de REV-013.)
- **O quê:** Secção 6 passa ao presente («Usa-se»); 7.1 passa a dizer o que se mediu (referência, J0 e J50 por ponto e por segmento) e que o estudo de ablação e as taxas de 25 % e 75 % ficam por fazer, só avançando se o janelamento mostrar benefício.
- **Porquê:** pedido do utilizador para atualizar o resto do LaTeX no que fizesse sentido.
- **Ficheiros afetados:** `latex/proposta_pt.tex`.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** compilação (ver REV-047).
- **Limitações:** **não** alterei o que o utilizador adiou ou que muda o âmbito (explicabilidade, calibração e *dashboard* no resumo, objetivo 5, 4.6 e 7.3; texto a vermelho «human-on-the-loop»). O texto a preto de REV-043 que descreve a referência manteve-se.
- **Pendentes:** as passagens adiadas acima.

### REV-049 — Gráfico de diagnóstico de uma viagem do `test`

- **Data:** 2026-11-23, 23:40 WET.
- **Cor:** Salmão `#FF8A80`, RGB (255, 138, 128). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** novo programa `src/ais/cli/plot_trip_diagnostic.py`, pedido pelo utilizador para ver porque a exatidão de J0 na viagem `219001624-2` é baixa. Lê só as previsões por ponto já geradas na abertura autorizada do `test` e desenha a classe real e a prevista pela referência, J0 e J50, e as probabilidades de pesca (`results/diagnostic_trip/219001624-2_classes.png`, não versionado).
- **Observado (apenas desta viagem, 1 053 pontos, 633 de pesca real):** exatidão da referência 83,7 %, de J0 42,0 % e de J50 80,4 %. As três curvas de probabilidade têm a mesma forma (sobem no início da pesca e descem nas mesmas pausas), mas em J0 a probabilidade na fase de pesca fica por volta de 0,3 a 0,5, abaixo do seu limiar de 0,60, pelo que J0 prevê quase tudo como navegação; a referência (cerca de 0,7, limiar 0,65) e J50 (cerca de 0,8 a 0,9, limiar 0,75) ficam acima do limiar. As três partem o segmento real de pesca em pedaços nas mesmas pausas. Não se sabe, só com este gráfico, o que representam as pausas.
- **Porquê:** diagnóstico pedido pelo utilizador. Não serve para escolher nada nem altera resultados.
- **Não feito:** o gráfico das coordenadas `x` por `y` desta viagem. Exige ler o ficheiro do `test`, um uso novo do conjunto reservado que a autorização das janelas (uma só abertura, já usada) não cobre; fica à espera de autorização explícita do utilizador.
- **Ficheiros afetados:** `src/ais/cli/plot_trip_diagnostic.py`, `README.md`, `PROGRESS.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (o `.tex` não foi alterado).
- **Validação:** o gráfico foi gerado e inspecionado; as exatidões saem do próprio programa. `pytest tests/`: 181 passaram (23:40 WET). O programa não tem teste automático.
- **Limitações:** uma única viagem, sem valor estatístico.
- **Pendentes:** autorização para as coordenadas.

### REV-050 — Leitura de diagnóstico de uma viagem do `test` (mecanismo e incidente)

- **Data:** 2026-11-23, 23:43 WET (leitura registada às 23:42:48 UTC).
- **Cor:** Violeta-claro `#B388FF`, RGB (179, 136, 255). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:**
  - `ais.phase1.reserved.load_reserved_diagnostic`: via própria para ler **uma viagem e algumas colunas** de um conjunto reservado, só para diagnóstico. Exige uma autorização com `finalidade = "diagnostico"`, `viagens_autorizadas`, `colunas_autorizadas` e `max_leituras`; recusa sempre o `validation`; regista o evento `diagnostic_read` (distinto de `open`, que continua a contar só as aberturas de seleção) antes de ler; só lê as linhas dessa viagem e as colunas pedidas.
  - `configs/authorizations/test_diagnostic_trip_219001624-2.json`: autorização escrita a partir da resposta do utilizador («sim, autorizo»), para **uma** leitura de `id`, `point_id`, `t`, `x` e `y` da viagem `219001624-2`, só para o gráfico de `x` por `y`.
  - `plot_trip_diagnostic --xy` desenha a trajetória por classe (real, referência, J0, J50), alinhada por `point_id`.
- **Incidente:** a leitura autorizada foi feita e registada, mas o **desenho falhou** (erro meu: opção de proporção inválida com eixos partilhados) e os dados lidos **não tinham sido guardados**. A leitura única ficou gasta sem produzir o gráfico. Não se reutilizou nem se aumentou a autorização por iniciativa própria: pediu-se nova autorização ao utilizador. O programa passou a **guardar os dados lidos antes de desenhar** (`results/diagnostic_trip/<id>_xy_lido.csv`) e o desenho foi testado com coordenadas falsas, sem dados reservados.
- **Porquê:** pedido do utilizador, para perceber a exatidão baixa de J0 nesta viagem.
- **Ficheiros afetados:** `src/ais/phase1/reserved.py`, `src/ais/cli/plot_trip_diagnostic.py`, `configs/authorizations/test_diagnostic_trip_219001624-2.json`, `tests/test_reserved_diagnostic.py`, `README.md`, `PROGRESS.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** 6 testes sintéticos novos (só a viagem e as colunas autorizadas, registo, segunda leitura recusada, recusas sem registo, finalidade errada, `validation`, ficheiro errado); `pytest tests/`: 187 passaram (23:43 WET). Exposição: o `access_log` tem um `diagnostic_read` de `219001624-2` (colunas `x`, `y`, `point_id`, `t`, `id`); nenhum valor foi visto nem usado.
- **Limitações:** o programa de desenho continua sem teste automático (só o teste manual com dados falsos). O gráfico de `x` por `y` **ainda não existe**.
- **Pendentes:** nova autorização do utilizador para uma leitura (com o âmbito acima).

### REV-051 — Segunda leitura de diagnóstico e gráfico de `x` por `y` da viagem 219001624-2

- **Data:** 2026-11-23, 23:46 WET (leitura registada às 23:45:53 UTC).
- **Cor:** Pêssego `#FFCC80`, RGB (255, 204, 128). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** nova autorização `configs/authorizations/test_diagnostic_trip_219001624-2_leitura2.json` (uma leitura de `id`, `point_id`, `t`, `x`, `y` da viagem `219001624-2`), escrita a partir do «sim, autorizo» do utilizador, porque a leitura de REV-050 ficou gasta sem gráfico. A anterior não se alterou. `plot_trip_diagnostic` ganhou `--auth` para indicar o ficheiro. A leitura foi feita **uma vez** e registada (`diagnostic_read`, 23:45:53 UTC); os dados lidos ficaram guardados em `results/diagnostic_trip/219001624-2_xy_lido.csv` e o gráfico em `results/diagnostic_trip/219001624-2_xy.png` (não versionados).
- **Observado (só desta viagem):** a pesca real é um troço retilíneo de cerca de 6 km no extremo sul, percorrido de ida e volta. A referência e J50 apanham a maior parte desse troço, mas dão navegação nos extremos (nas viragens). J0 dá navegação em quase todo o troço e só acerta uns pontos de pesca; o resto da viagem (a transição até à zona de pesca) é navegação nas quatro.
- **Porquê:** diagnóstico pedido pelo utilizador. Não escolhe nada nem altera resultados.
- **Ficheiros afetados:** `src/ais/cli/plot_trip_diagnostic.py`, `configs/authorizations/test_diagnostic_trip_219001624-2_leitura2.json`, `PROGRESS.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** `pytest tests/`: 187 passaram (23:46 WET); gráfico inspecionado. O programa de desenho não tem teste automático.
- **Limitações:** uma única viagem. O `access_log` tem agora **duas** leituras de diagnóstico desta viagem (a primeira, gasta sem gráfico, e esta); nenhuma é uma abertura de seleção.
- **Pendentes:** nenhum deste pedido.

### REV-052 — Refactoring de leitura da proposta LaTeX

- **Data:** 2026-11-23, 23:57 WET.
- **Cor:** Bordô `#880E4F`, RGB (136, 14, 79) (verificada contra o registo: não repete nenhuma cor anterior).
- **O quê:** a pedido do utilizador, que sentia dificuldade em ler o relatório (figuras acumuladas, texto pouco corrido). Decisões dele: condensar com anexo; fundir figuras; manter as cores; Secção 8 com resumo e comparação primeiro.
  - **Secção 8:** abre com um resumo de três pontos e uma tabela de resumo por ponto; 8.1, 8.2 e 8.3 reduzidas a um parágrafo ou dois cada; 8.4 com a comparação (por ponto, por segmento), a resposta à RQ1 e as limitações em lista. 9 figuras e 6 tabelas passaram a **5 figuras** (perda; matrizes e exatidão por viagem; segmentos e linha temporal, em três blocos) e **3 tabelas** em texto, com as métricas por classe no anexo.
  - **4.3 e 4.4** condensadas; a 4.4 ganhou uma tabela com o protocolo das três experiências. **Secção 5** condensada (frases curtas, listas em «Porquê estes valores»); a tabela da arquitetura e o desenho da rede ficaram como estavam.
  - **Anexo A** novo: pormenores do janelamento (última janela, lotes e enchimento, perda e reconstrução, treino) e a tabela de métricas por classe.
  - `placeins` com a opção `section`, para as figuras não saltarem de secção.
  - `build_window_results`: figuras fundidas `janelas_perda.png` e `janelas_matrizes.png` (a referência entra nas curvas de perda e nas matrizes) e macros `\resBsPassos`, `\resBsPassosTotal`, `\resBsEpocas` e `\resBsSegundos`. As quatro figuras por variante deixaram de se gerar e foram retiradas do repositório.
- **Porquê:** legibilidade. Nenhum resultado, número ou conclusão mudou: todos os números continuam a vir de macros geradas e o texto das conclusões e das limitações é o mesmo, mais curto.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `latex/generated/resultados_janelas.tex`, `latex/figures/janelas_*.png`, `src/ais/cli/build_window_results.py`, `PROGRESS.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**; `pdflatex` + `bibtex` sem erros, **9 páginas** (antes 11; limite de 15), 0 referências indefinidas, sem caixas largas; páginas inspecionadas.
- **Validação:** compilação e inspeção visual das páginas; `pytest tests/`: 187 passaram (23:57 WET). Não se alterou código de treino, de seleção nem de dados.
- **Limitações:** o texto reescrito é meu; o utilizador ainda não o leu. O texto que ficou a preto das revisões anteriores (por exemplo, a tabela da arquitetura, a Secção 6 e 7.2) não foi tocado. Tudo o que foi reescrito está agora na cor desta revisão, por isso a cor deixa de distinguir o que é de revisões anteriores. As quatro figuras `final_*.png` da referência continuam geradas mas já não são usadas.
- **Pendentes:** as passagens adiadas de REV-041 (explicabilidade, calibração e *dashboard*, «human-on-the-loop»).

### REV-053 — Medição final no `validation` e Secção 9

- **Data:** 2026-11-24, 00:30 a 00:37 WET (escolha do modelo gravada às 00:32:09 UTC, abertura do `validation` às 00:32:09 UTC, fim às 00:32:10; commit de preparação `9ab2e46`).
- **Cor:** Azul-escuro `#0D47A1`, RGB (13, 71, 161) (verificada contra o registo: não repete nenhuma cor anterior).
- **O quê:**
  - Pedido do utilizador: escolher o melhor dos três modelos, medi-lo no `validation` e acrescentar uma Secção 9 antes dos anexos. Escrevi, **antes de abrir**, o protocolo `configs/selection_protocol_validation.json` (`medicao_final_v1`) e a autorização `configs/authorizations/validation_final.json` (uma abertura, só do modelo escolhido).
  - **Critério de escolha (declarado antes, só com o `test`):** maior F1 médio por ponto; empate pela exatidão e depois pela ordem referência, J0, J50. Resultado: **referência** (F1 médio 0,945; exatidão 94,7 %), à frente de J50 (0,934; 93,7 %) e J0 (0,931; 93,4 %). Época 162 e limiar 0,65.
  - `src/ais/cli/final_validation.py`: verifica os três modelos congelados, escolhe o modelo e grava a escolha **antes** de abrir, abre o `validation` **uma só vez** e mede só o modelo escolhido; `build_validation_results.py` gera macros e figuras a partir dos ficheiros já gerados, sem reabrir. `build_final_results` e `build_window_results` passaram a aceitar a abertura do `validation` pela medição final.
  - **Resultado no `validation` (18 viagens, 209 016 pontos):** exatidão 94,4 % (11 662 erros; regra da classe maioritária: 83,2 %); no `test`, a mesma rede teve 94,7 % (61,2 %). Pesca: sensibilidade 0,938 e precisão 0,995. Navegação: sensibilidade 0,976 e **precisão 0,760** (0,900 no `test`), porque 10 836 pontos de pesca são previstos como navegação e a navegação é minoritária (35 052 pontos). Por viagem: de 40,4 % (viagem `219020187-4`) a 99,7 %, mediana 98,2 %; uma viagem não supera a regra da classe maioritária. Por segmento: pesca com 18 segmentos reais e 486 previstos (fragmentação 27,0; F1 de segmentos 0,028), navegação com 35 e 502 (F1 0,119).
  - **Secção 9** da proposta (9.1 escolha, 9.2 resultados, 9.3 leitura e limitações), antes do anexo, e as frases que diziam que o `validation` não tinha sido aberto foram atualizadas.
- **Porquê:** Marcos 6 e 7, a pedido do utilizador.
- **Ficheiros afetados:** `configs/selection_protocol_validation.json`, `configs/authorizations/validation_final.json`, `src/ais/cli/final_validation.py`, `src/ais/cli/build_validation_results.py`, `src/ais/cli/build_window_results.py`, `src/ais/cli/build_final_results.py`, `tests/test_final_validation.py`, `latex/proposta_pt.tex`, `latex/generated/resultados_validacao.tex`, `latex/figures/validacao_*.png`, `README.md`, `PROGRESS.md`, `handoff.md`, `docs/00`, `docs/02`, `docs/03`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**; `pdflatex` + `bibtex` sem erros, 11 páginas (limite de 15), 0 referências indefinidas, páginas inspecionadas.
- **Validação:** 5 testes sintéticos de ponta a ponta da medição (escolha e desempates, uma só abertura, segunda recusada, modelo de janelas, bloqueio antes de abrir se o modelo estiver adulterado, autorização sem a bandeira do `validation`); 192 testes a passar antes e depois da medição. Proveniência verificada em `build_validation_results`: `validation` aberto uma só vez ao abrigo da autorização da medição final, escolha gravada antes da abertura, só o modelo escolhido medido, checkpoints congelados conferem por hash.
- **Limitações:** uma só medição, em 18 viagens, sem intervalo de incerteza; J0 e J50 **não** foram medidas no `validation`, pelo que a resposta à RQ1 continua a assentar no `test`, que é otimista; a divisão é por viagem (não se afirma generalização a navios inéditos). **O `validation` ficou gasto:** já não pode servir para medir mais nada, incluindo um futuro pós-processamento (seria uma segunda abertura, proibida pelo protocolo).
- **Pendentes:** decisão do utilizador sobre o pós-processamento (RQ2 e RQ3), que só poderia ser avaliado no `test`.

### REV-054 — Handoff reescrito depois do Marco 4 e da medição final

- **Data:** 2026-11-24 00:42 WET.
- **Cor:** Verde-água `#00BFA5`, RGB (0, 191, 165). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** a pedido do utilizador, `handoff.md` reescrito de raiz, no mesmo formato dos anteriores: data e hora, tabela da última validação (testes, LaTeX, git, treinos, seleção, medição final), cronologia dos commits, como retomar, objetivo, **resumo cronológico do que se fez** (novo), estado, decisões, ficheiros, comandos, o que falhou, o que fazer a seguir, regras e preferências. Corrigidas as duplicações e as contagens desatualizadas do handoff anterior (187 testes, uma frase repetida sobre o push, o diagnóstico descrito duas vezes) e registado o conflito entre o pedido de push do utilizador e o `AGENTS.md` §6.
- **Porquê:** pedido do utilizador, para outra sessão retomar com o que foi feito e o que falta.
- **Ficheiros afetados:** `handoff.md`, `PROGRESS.md`, `README.md` (intervalo de REV), `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (o `.tex` não foi alterado).
- **Validação:** `pytest tests/`: 192 passaram e `pdflatex` + `bibtex`: 11 páginas, 0 erros, 0 referências indefinidas (ambos às 00:41 WET); horas e commits lidos do relógio e do `git log`; números copiados de `final_validation.json`, `final_results_windows.json` e do `access_log`.
- **Limitações:** a tabela da última validação fica desatualizada assim que algo mudar; o handoff diz-o. O `AGENTS.md` §6 e a autorização de push continuam em conflito, sem decisão do utilizador.
- **Pendentes:** os do handoff («O que fazer a seguir»); push de `d6111f6` e deste commit, só a pedido do utilizador.

### REV-055 — Regra do push: só a pedido explícito do utilizador

- **Data:** 2026-11-24 00:46 WET.
- **Cor:** Rosa-claro `#F06292`, RGB (240, 98, 146). Só marcador do registo; não há alteração ao `.tex`.
- **O quê:** por instrução do utilizador, a regra do push muda. **Antes** (`AGENTS.md` §6): o agente nunca faz push, o push é exclusivo do utilizador. **Agora:** quando o utilizador pede push, no chat ou nas suas instruções (por exemplo, no handoff), o agente envia como se fosse ele, sem pedir confirmação nem repetir a autorização; por iniciativa própria, ou a trabalhar sozinho sem pedido explícito, nunca; `--force` só com pedido próprio e risco explicado; os subagentes nunca fazem push; antes de enviar, verificar branch, remoto e commits (sem dados nem segredos).
- **Porquê:** o utilizador resolveu o conflito entre o §6 e os pedidos de push que ia fazendo.
- **Ficheiros afetados:** `AGENTS.md` (§6), `CLAUDE.md`, `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** releitura dos documentos à procura de contradições sobre o push. Sem código nem LaTeX alterados.
- **Limitações:** a regra é mais permissiva, mas continua a exigir pedido explícito; um pedido genérico («continua») não é pedido de push.
- **Pendentes:** nenhum.

### REV-056 — Pós-processamento: método na proposta, filtro e plano do Marco 5

- **Data:** 2026-11-25 19:13 WET.
- **Cor:** Laranja-escuro `#D84315`, RGB (216, 67, 21).
- **O quê:** decisões do utilizador para o Marco 5 (janela gaussiana de 13 pontos, σ = 13/6, sobre as probabilidades da referência, limiar 0,65, aplicada uma vez às previsões guardadas do `validation`); plano de ação em `docs/04_pos_processamento.md`; filtro em `postprocessing.py` com testes; figura gerada; nova Secção 10 da proposta e frase da 4.5. Na mesma interação, retiradas as menções ao «OOI» dos documentos (sem revisão própria, por decisão do utilizador).
- **Porquê:** o utilizador quer descrever o método na proposta antes dos resultados.
- **Ficheiros afetados:** `latex/proposta_pt.tex` (preâmbulo, 4.5, rótulo da 5.4, Secção 10), `latex/figures/posproc_janela.png`, `src/ais/phase1/postprocessing.py`, `src/ais/cli/plot_postprocessing_kernel.py`, `tests/test_postprocessing.py`, `docs/04_pos_processamento.md`, `PROGRESS.md`, `README.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado** (método); resultados pendentes.
- **Validação:** 203 testes a passar; `pdflatex` + `bibtex` 13 páginas, 0 erros.
- **Limitações:** as anotações do `validation` são usadas uma segunda vez para medir, a partir das previsões já guardadas, sem reabrir os dados nem voltar a correr a CNN (esclarecido com o utilizador; protocolo curto e confirmação no chat em vez de autorização formal); o exemplo da figura é sintético.
- **Pendentes:** protocolo curto (depois do «sim» do utilizador), aplicação única e resultados.

### REV-057 — Pós-processamento executado: resultados no validation

- **Data:** 2026-11-25 19:50 WET.
- **Cor:** Dourado-escuro `#B8860B`, RGB (184, 134, 11).
- **O quê:** protocolo `posproc_validation_v1` commitado antes; programa de execução única, testes, verificação independente, macros e figuras; execução única; Subsecções 10.4 e 10.5 da proposta, frase final da 10.3 e limitação «Fragmentação» da Secção 9. Resultados: exatidão 94,4 % → 94,5 %; segmentos de pesca previstos 486 → 255 (reais 18), de navegação 502 → 272 (reais 35); F1 de segmentos de pesca 0,028 → 0,066 e de navegação 0,119 → 0,221; 784 pontos mudam (514 corrigidos, 270 estragados).
- **Porquê:** decisão do utilizador de medir o pós-processamento sobre as previsões já guardadas da medição final.
- **Ficheiros afetados:** `configs/postproc_protocol.json`, `src/ais/cli/postproc_validation.py`, `src/ais/cli/build_postproc_results.py`, `src/ais/cli/verify_postproc_independent.py`, `src/ais/phase1/postprocessing.py`, `tests/test_postproc_validation.py`, `tests/test_postprocessing.py`, `latex/proposta_pt.tex`, `latex/generated/resultados_posproc.tex`, `latex/figures/posproc_resultados.png`, `latex/figures/posproc_viagem.png`, `docs/00`, `docs/04`, `PROGRESS.md`, `README.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**; 14 páginas, 0 erros.
- **Validação:** 224 testes; verificação independente 19/19; execução registada (`postproc_start`, `postproc_done`) em `results/access_log.jsonl`.
- **Limitações:** segunda utilização das anotações do `validation`; só a referência (RQ3 sem resposta); uma semente, 18 viagens, sem intervalo de incerteza. A segunda implementação foi escrita por um modelo externo a partir da descrição; confere com a do projeto, mas partilha as mesmas convenções descritas.
- **Pendentes:** nenhum do Marco 5.

### REV-058 — Análise dos buracos no test para escolher uma nova janela do pós-processamento

- **Data:** 2026-11-25 20:00 WET.
- **Cor:** Azul-acinzentado `#546E7A`, RGB (84, 110, 122). Só marcador do registo; o `.tex` não foi alterado.
- **O quê:** funções e programa de análise do comprimento dos blocos de erro ("buracos") nas previsões da referência no `test` e no treino; cobertura de cada janela candidata (13 a 401 pontos).
- **Porquê:** o utilizador considerou insuficiente a janela de 13 (REV-057) e quer escolher outra no `test` antes de uma nova aplicação única ao `validation`. **Registo de integridade:** a aplicação de REV-057 ao `validation` existiu e a nova escolha é posterior a esse resultado; por decisão do utilizador isto não entra na proposta.
- **Ficheiros afetados:** `src/ais/phase1/postprocessing.py`, `src/ais/cli/analyze_error_runs.py`, `tests/test_postprocessing.py`, `configs/authorizations/test_postproc_window.json`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável** (por agora).
- **Validação:** 227 testes; leituras do `test` registadas.
- **Pendentes:** protocolo v2 (301 pontos, escolhidos pelo utilizador; efeito no `test` em `results/postproc_window_analysis/test_eval.json`), aplicação única, atualização dos números e figuras da Secção 10.

### REV-059 — Pós-processamento v2: janela de 301 pontos no validation

- **Data:** 2026-11-25 20:33 WET.
- **Cor:** Magenta-escuro `#8B008B`, RGB (139, 0, 139).
- **O quê:** protocolo v2 e programa com execução única por versão; execução única no `validation`; verificação independente; Secção 10 da proposta (tamanho, σ, justificação, fórmula, legendas, 10.4 e 10.5) e figuras e macros regeneradas. Resultados: exatidão 94,4 % → 94,8 % (11 662 → 10 790 erros); segmentos de pesca previstos 486 → 32 (reais 18), de navegação 502 → 49 (reais 35); F1 de segmentos de pesca 0,028 → 0,600 e de navegação 0,119 → 0,786; 4 100 pontos mudam (2 486 corrigidos, 1 614 estragados); melhoram 11 viagens e pioram 7, a pior `219020187-4` de 40,4 % para 19,7 %.
- **Porquê:** decisão do utilizador de refazer o pós-processamento com uma janela maior, escolhida no `test` (REV-058).
- **Ficheiros afetados:** `configs/postproc_protocol_v2.json`, `src/ais/cli/postproc_validation.py`, `src/ais/cli/build_postproc_results.py`, `src/ais/cli/verify_postproc_independent.py`, `src/ais/cli/plot_postprocessing_kernel.py`, `tests/test_postproc_validation.py`, `latex/proposta_pt.tex`, `latex/generated/resultados_posproc.tex`, `latex/figures/posproc_*.png`, `docs/04`, `PROGRESS.md`, `README.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**; 14 páginas, 0 erros. O texto de REV-056/REV-057 que dependia dos 13 pontos foi substituído por texto `rev059`; o restante mantém-se.
- **Validação:** 243 testes; verificação independente 19/19; eventos `postproc_start`/`postproc_done` com `posproc_validation_v2` no `access_log.jsonl`.
- **Limitações:** **registo de integridade** — a v1 (13 pontos) foi aplicada ao `validation` antes desta decisão; por decisão do utilizador não é mencionada na proposta (está em `docs/04` §5 e REV-057/REV-058). Terceira utilização das anotações do `validation`. Uma semente, 18 viagens, sem intervalo de incerteza.
- **Pendentes:** nenhum do Marco 5.

### REV-060 — Conclusões da proposta (RQ1 a RQ3)

- **Data:** 2026-11-25 20:39 WET.
- **Cor:** Violeta-avermelhado `#C71585`, RGB (199, 21, 133).
- **O quê:** nova Secção 11 «Conclusões» (`sec:conclusoes`): RQ1, RQ2, RQ3 sem resposta e porquê, critérios de sucesso e trabalho futuro.
- **Porquê:** pedido do utilizador; a proposta não tinha uma secção que juntasse as respostas.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `PROGRESS.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **atualizado**; 15 páginas (limite), 0 erros.
- **Validação:** compilação e leitura da página; números só por macros já geradas.
- **Limitações:** a RQ3 e a explicabilidade (critério iii) não foram estudadas; a proposta ficou no limite de páginas.
- **Pendentes:** passagens adiadas do LaTeX (resumo, objetivo 5, 4.6, 7.1, 7.3, «human-on-the-loop»).

### REV-061 — Handoff reescrito depois do Marco 5 e das conclusões

- **Data:** 2026-11-25 20:47 WET.
- **Cor:** Ciano-claro `#26C6DA`, RGB (38, 198, 218). Só marcador do registo; o `.tex` não foi alterado.
- **O quê:** `handoff.md` reescrito de raiz para o próximo agente; linha do Marco 6 em `docs/00` corrigida.
- **Porquê:** pedido do utilizador, antes do push.
- **Ficheiros afetados:** `handoff.md`, `docs/00_projeto_e_decisoes.md`, `PROGRESS.md`, `README.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** 243 testes; LaTeX completo sem erros (20:46 WET); horas lidas com `date` e commits com `git log`.
- **Limitações:** a tabela da última validação desatualiza-se com o próximo commit.
- **Pendentes:** os do handoff («O que fazer a seguir»).

### REV-062 — Passagens adiadas da proposta: texto alinhado com o que foi feito

- **Data:** 2026-11-25 21:14 WET.
- **Cor:** Azul-aço `#4682B4`, RGB (70, 130, 180).
- **O quê:** (1) «*human-on-the-loop*» deixa de estar a vermelho (resumo e objetivos); (2) resumo: explicabilidade e confiança calibrada estavam previstas, não foram concluídas, ficam para trabalho futuro; (3) «(Kaggle)» mantido (os PDFs da bibliografia não referem o Zenodo; decisão do utilizador); (4) objetivo 3: pós-processamento aplicado ao melhor modelo testado; (5) objetivo 5: nota de não concluído; (6) figura da abordagem: caixa «Explicabilidade / decisão humana» e a seta para ela a tracejado, com nota na legenda; (7) contribuições reais em vez de «contribuições esperadas»; (8) 4.6: a saída real e nota de não concluído; (9) 7.1: **cortado** o estudo de ablação com quatro variantes e as taxas de 25 % e 75 % (texto antigo: «O estudo de ablação previsto, com quatro variantes […] ficam por analisar as de 25 % e 75 % e o nível de regularização temporal»), título passa a «Métricas»; (10) 7.3: o que se fez e nota de não concluído; (11) trabalho futuro remete para a caixa a tracejado. Formulação pedida pelo utilizador: estava previsto e não foi concluído nesta fase, sem dar motivo.
- **Porquê:** pedido do utilizador; eram passagens que contradiziam o trabalho feito.
- **Ficheiros afetados:** `latex/proposta_pt.tex`, `.gitignore` (`docs/bibliografia/`, decisão do utilizador), `PROGRESS.md`, `REVISION_LOG.md`, `handoff.md`.
- **Correspondência no LaTeX:** **atualizado**; 16 páginas (o tamanho trata-se depois), 0 erros.
- **Validação:** compilação; páginas 1 e 2 inspecionadas; sem números novos.
- **Pendentes:** lista da releitura das secções 5.3 a 7.3, Problema e Contexto, para decisão do utilizador.

### REV-063 — Tabela da releitura da proposta (docs/05)

- **Data:** 2026-11-25 21:23 WET.
- **Cor:** Laranja-coral `#FF7043`, RGB (255, 112, 67). Só marcador do registo; o `.tex` não foi alterado.
- **O quê:** novo `docs/05_releitura_proposta.md` com a tabela A a H das passagens da proposta que ainda contradizem o trabalho (velocidade em m/s, método de Wu et al., «referência central», cooperação humano-IA, figura da abordagem, definição de estabilidade na 7.1, escolhas feitas no `test` e reutilização do `validation` na 7.2, reprodutibilidade), com a recomendação para cada uma. No ponto G, por indicação do utilizador, a escolha dos 301 pontos explica-se pela medição no `test` do comprimento dos blocos de pontos mal classificados e do segmento real mais curto. Handoff, PROGRESS e README atualizados.
- **Porquê:** pedido do utilizador, antes de aplicar as alterações.
- **Ficheiros afetados:** `docs/05_releitura_proposta.md`, `handoff.md`, `PROGRESS.md`, `README.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **pendente** (a aplicar em REV-064, quando o utilizador o pedir).
- **Validação:** 243 testes; LaTeX completo sem erros (16 páginas), às 21:22 WET. Verificado no código que a velocidade usada é `speed_calc_mps`.
- **Limitações:** a Secção 10.2 (REV-059) tem números dos blocos de erro escritos à mão; devem passar a macros geradas (AGENTS §10). Registado em `docs/05`.
- **Pendentes:** aplicar A a H.

### REV-064 — Plano de reescrita da proposta (docs/06)

- **Data:** 2026-11-25 21:59 WET.
- **Cor:** Verde-musgo `#33691E`, RGB (51, 105, 30). Só marcador do registo e dos documentos; o `.tex` não foi alterado.
- **O quê:** novo `docs/06_plano_reescrita.md`: princípios, decisões pendentes D1 a D6, estrutura nova com orçamento de páginas, destino de figuras e tabelas, correções obrigatórias (A a H e I a R), fases e critérios de conclusão. `docs/05` passa a remeter para o plano; `README.md` e o «Estado atual» do `PROGRESS.md` atualizados (linhas desatualizadas corrigidas); `handoff.md` aponta o novo próximo passo.
- **Porquê:** o utilizador pediu a reestruturação (reescrita) da proposta, aprovou o género de relatório do trabalho feito e pediu o plano.
- **Ficheiros afetados:** `docs/06_plano_reescrita.md`, `docs/05_releitura_proposta.md`, `README.md`, `PROGRESS.md`, `handoff.md`, `REVISION_LOG.md`.
- **Correspondência no LaTeX:** **pendente** (REV-065, depois das decisões).
- **Validação:** o plano assenta na leitura do `.tex`, do PDF compilado e do código dos geradores; testes (243) e compilação (16 páginas) feitos às 21:26 WET, antes de só se alterar Markdown.
- **Limitações:** as páginas por secção são estimativas; as afirmações do trabalho relacionado ainda não foram confirmadas artigo a artigo (fase 2).
- **Pendentes:** decisões D1 a D6 e execução do plano.
- **Complemento (22:25 WET, mesma revisão):** por proposta do utilizador, o plano passa a ter D7 (ficheiro novo `relatorio_pt.tex` ou o mesmo) e D8 (versão de segurança no commit `7d60861`, com etiqueta e instruções no `README.md`). Pendentes: D1 a D8. Sem alterações ao `.tex`, sem etiqueta nem commit.

### REV-065 — Relatório novo (`relatorio_pt.tex`) e versão de segurança

- **Data:** 2026-11-25, 22:36 a 22:44 WET (em curso).
- **Cor:** Azul-profundo `#01579B`, RGB (1, 87, 155). Só marcador do registo e dos documentos: por instrução do utilizador (D2), o texto do relatório é escrito **a preto**.
- **O quê:** etiqueta `proposta-pt-v1` sobre `7d60861` e instruções de recuperação no `README.md`; `AGENTS.md` §8 (documento ativo e exceção às cores); novo `latex/relatorio_pt.tex` com as secções 4 a 6, o anexo e a lista de limitações; `build_window_analysis_macros`, `resultados_buracos.tex`, `build_window_results --report-figures-only`, duas figuras novas e a autorização `test_report_figures`; verificação bibliográfica em `docs/06` §8.
- **Texto da proposta que não passa para o relatório:** fica integralmente em `proposta_pt.tex`. Nas secções já escritas saem, face a ele: a definição de «estável» (7.1), a frase de que o pós-processamento «ainda não foi estudado» (9), «uma única vez» e «nada é escolhido com estes resultados» sobre o filtro (10.3), a afirmação de que a única diferença é o janelamento (4.2 e 4.4), a tabela da arquitetura, a tabela da escolha do modelo, as matrizes e as barras por segmento.
- **Porquê:** pedido do utilizador (D1 a D8 aceites).
- **Ficheiros afetados:** `AGENTS.md`, `README.md`, `docs/06_plano_reescrita.md`, `latex/relatorio_pt.tex`, `latex/generated/resultados_buracos.tex`, `latex/figures/janelas_{viagens,linha_temporal}_ref.png`, `src/ais/cli/{build_window_analysis_macros,build_window_results}.py`, `tests/test_window_analysis_macros.py`, `configs/authorizations/test_report_figures.json`, `PROGRESS.md`, `REVISION_LOG.md`, `handoff.md`; `latex/watch_latex.sh` (não versionado).
- **Correspondência no LaTeX:** **parcial** (`relatorio_pt.tex`; faltam resumo, secções 1 a 3, ética e conclusões).
- **Validação:** 247 testes; compilação com 7 páginas, sem erros; páginas inspecionadas; ficheiros antigos de `latex/` iguais aos da etiqueta.
- **Limitações:** sem referências bibliográficas até à secção 2; texto ainda não revisto pelo utilizador nem por revisor independente.
- **Pendentes:** resto do relatório e fecho de `docs/05`.
- **Complemento (22:55 WET, mesma revisão):** escritas as secções 1 a 3, a ética e dimensão humana, as conclusões, o resumo e a bibliografia (10 páginas, sem citações por resolver; 247 testes). `docs/00`, `docs/03` e `docs/05` alinhados. Face à proposta, saem ainda: «até cerca de 20 % da captura mundial», substituído pelos valores de Agnew; a frase «principal fonte» sobre o AIS; Cheng apresentado como deteção de pesca. Revisão independente em curso.
- **Complemento (23:00 WET, mesma revisão):** achados da revisão independente aplicados (escolha da janela, critério da medição final, atribuição à sobreposição, resumo, usos da validação, afirmações sobre o AIS e o F1 de segmentos, 128 viagens, entrada `ferreira2022full`). 247 testes; 10 páginas sem erros. **Correspondência no LaTeX: atualizado** (`relatorio_pt.tex`). Pendente: leitura do utilizador.
- **Complemento (23:03 WET, mesma revisão):** a pedido do utilizador, envio do `main` e da etiqueta `proposta-pt-v1` para o GitHub; `README.md`, `handoff.md` e `PROGRESS.md` acertados. Sem alterações ao `.tex`.

### REV-066 — Retirada a proposta em LaTeX; documentos preparados para nova conversa

- **Data:** 2026-11-25, 23:09 a 23:12 WET.
- **Cor:** Roxo-vivo `#8E24AA`, RGB (142, 36, 170). Marcador nos documentos; no `.tex` só mudou um comentário, sem texto visível, por isso sem cor.
- **O quê:** removido `latex/proposta_pt.tex`; acrescentado `latex/proposta_pt.pdf`; relatório compilado para `latex/build/`; apagadas as pastas locais `build/check` e `build/relatorio`; `README.md` refeito; `handoff.md` reescrito de raiz; topo do `PROGRESS.md` refeito; `AGENTS.md` §1 e §8, `CLAUDE.md` e `docs/00`, `01`, `04`, `05`, `06` atualizados.
- **Porquê:** pedido do utilizador, para arrumar o que já não se usa e continuar numa nova conversa.
- **Recuperação:** etiqueta `proposta-pt-v1` (commit `7d60861`). A regra de só acrescentar ficheiros partilhados deixa de existir; repor `latex/` inteiro pela etiqueta partiria uma citação do relatório (avisado no `README.md` e em `docs/06`).
- **Correspondência no LaTeX:** **atualizado** (só o comentário do `relatorio_pt.tex`).
- **Validação:** 247 testes; relatório com 10 páginas, sem referências em falta; recuperação ensaiada num clone.
- **Pendentes:** leitura do relatório; arrumação técnica opcional.

### REV-067 — Documentos concluídos arquivados e `docs/00` reescrito

- **Data:** 2026-11-25, 23:16 a 23:17 WET.
- **Cor:** Vermelho-índia `#CD5C5C`, RGB (205, 92, 92). Marcador no `docs/00`; sem alterações ao `.tex`.
- **O quê:** etiqueta `docs-historico-v1` sobre `b8580b5`; `docs/00` reescrito (objetivo, decisões, respostas, marcos, modelos e protocolos, filtro com o registo da versão de 13 pontos, acesso aos dados, avaliação, referências verificadas, ambiente, arquivo); removidos `docs/02_cnn_viagem_completa.md`, `03_cnn_janelamento.md`, `04_pos_processamento.md`, `05_releitura_proposta.md` e `06_plano_reescrita.md`; `docs/01` com as remissões acertadas; `README.md`, `AGENTS.md` §1, `handoff.md` e `PROGRESS.md` atualizados.
- **Porquê:** pedido do utilizador: documentos desatualizados ou concluídos vão para o GitHub e saem da pasta.
- **Texto eliminado:** os contratos função a função, a lista de testes, o plano e as tabelas completas da análise de janelas ficam só na etiqueta.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** conteúdo da etiqueta confirmado; remissões revistas. Sem alterações a código nem ao relatório.
- **Pendentes:** leitura do relatório.
- **Complemento (23:21 WET, mesma revisão):** o utilizador confirmou a pasta `docs` como ficou; GitHub verificado e já atualizado; `handoff.md`, `README.md` (comportamento do vigilante) e `PROGRESS.md` atualizados, com commit e push a pedido. Sem alterações a código nem ao `.tex`.
- **Complemento (23:23 WET, mesma revisão):** o utilizador parou o vigilante antigo; `handoff.md` e `PROGRESS.md` acertados. Sem alterações a código nem ao `.tex`.
- **Complemento (23:24 WET, mesma revisão):** o utilizador parou também o vigilante novo; `handoff.md` e `PROGRESS.md` acertados. Sem alterações a código nem ao `.tex`.

### REV-068 — Ressalva sobre o filtro retirada do resumo

- **Data:** 2026-11-25, 23:34 a 23:35 WET.
- **Cor:** Terra de Siena `#A0522D`, RGB (160, 82, 45). Marcador no `PROGRESS.md`; no `.tex` só houve eliminação, sem texto novo para colorir.
- **O quê:** no resumo de `latex/relatorio_pt.tex`, retirado «; este resultado não vem de uma medição independente»; `PROGRESS.md`, `handoff.md` e `README.md` atualizados.
- **Porquê:** pedido do utilizador.
- **Texto eliminado:** «este resultado não vem de uma medição independente».
- **Efeito:** o resumo apresenta os valores do filtro sem ressalva; ela continua no protocolo, nos resultados, nas limitações e nas conclusões.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** relatório com 10 páginas, sem erros nem referências em falta.
- **Pendentes:** leitura do relatório.
- **Complemento (23:37 WET, mesma revisão):** envio para o GitHub pedido pelo utilizador; `handoff.md` e `PROGRESS.md` acertados. Sem alterações a código nem ao `.tex`.
- **Complemento (23:39 WET, mesma revisão):** a pedido do utilizador, `handoff.md` e `PROGRESS.md` preparados para uma nova conversa, com nova validação (247 testes, relatório com 10 páginas, GitHub em `6249d54`). Sem alterações a código nem ao `.tex`.

### REV-069 — Primeira janela do filtro (13 pontos) contada no relatório

- **Data:** 2026-11-25, até 23:55 WET.
- **Cor:** Azul-ardósia médio `#7B68EE`, RGB (123, 104, 238).
- **O quê:** `latex/relatorio_pt.tex`: resumo, «Escolha da janela do filtro», «Filtro temporal (RQ2)» e trabalho futuro (outras dimensões, maiores e menores, e outros tipos de janela); `xcolor` e `rev069` no preâmbulo. `build_postproc_results --first-version-only` gera `latex/generated/resultados_posproc_v1.tex` dos resumos guardados da v1 (sem ler previsões), com teste sintético novo. `README.md`, `docs/00` §5.3, `PROGRESS.md` e `handoff.md` atualizados.
- **Porquê:** pedido do utilizador: dizer que se testou primeiro 13 pontos e depois 301, e deixar o estudo de mais valores e tipos de janela para trabalho futuro.
- **Rigor:** o utilizador admitiu que a versão de 13 pontos talvez tivesse piorado um pouco; os registos mostram um ganho pequeno no total (12 viagens melhoram, 6 pioram), e é isso que o relatório diz.
- **Texto eliminado:** «Um filtro gaussiano» (resumo, substituído); «O tamanho» passou a «Este tamanho»; «Esta foi também posterior à medição de uma primeira versão do filtro na validação (Secção das limitações).».
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 248 testes; verificação independente da v1 com 19 de 19 valores; relatório com 10 páginas, sem erros nem referências em falta.
- **Pendentes:** leitura do relatório.

### REV-070 — Números de linha nas margens exteriores

- **Data:** 2026-11-25, até 23:59 WET.
- **Cor:** Cinzento-esverdeado escuro `#2F4F4F`, RGB (47, 79, 79). Marcador no `PROGRESS.md`; sem alterações ao `.tex`.
- **O quê:** `latex/watch_latex.sh` (local, não versionado) repete o `pdflatex` depois do `bibtex` até o `.aux` estabilizar (máximo 8 passagens) e ganha `--once`; `README.md` com o procedimento manual corrigido; `PROGRESS.md` e `handoff.md` atualizados.
- **Porquê:** o utilizador viu números de linha entre as colunas (por exemplo 41, 42, 81, 82, 137 e 188).
- **Causa:** o `lineno` decide a margem com o que ficou no `.aux` da passagem anterior; depois do `bibtex` eram precisas mais passagens do que as duas feitas.
- **Correspondência no LaTeX:** **não aplicável** (o texto não mudou; só a compilação).
- **Validação:** compilação do zero: 10 páginas, os 647 números de linha nas margens exteriores (posições lidas com `pdftotext -bbox` e páginas revistas em imagem). Testes não repetidos (sem alterações a código Python).
- **Pendentes:** o utilizador reiniciar o vigilante que está a correr.

### REV-071 — Página 8 preenchida nas duas colunas

- **Data:** 2026-11-26, até 00:03 WET.
- **Cor:** Azul-ardósia escuro `#483D8B`, RGB (72, 61, 139). Marcador no `PROGRESS.md`; no `.tex` só mudou a disposição, sem texto novo para colorir.
- **O quê:** em `latex/relatorio_pt.tex`, o `\FloatBarrier` saiu de antes do `\appendix` e passou para antes das referências; o anexo começa na página 8, a seguir às conclusões.
- **Porquê:** pedido do utilizador: a página 8 só tinha um bloco pequeno de texto na coluna da esquerda. A entrada da REV-070 chamava-lhe, por erro, página 7.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 10 páginas, sem referências em falta; 647 números de linha nas margens exteriores; páginas 8 e 9 revistas em imagem. Testes não repetidos (sem alterações a código).
- **Pendentes:** leitura do relatório.

### REV-072 — «Referência» passa a «baseline» e texto do relatório todo a preto

- **Data:** decidida em 2026-11-26 antes da REV-073 e aplicada depois dela, até 00:27 WET.
- **Cor:** **preto**, por instrução do utilizador (a cor `#8B4513`, antes reservada, não é usada). Retirada também a cor `rev069` do `.tex`.
- **O quê:** *baseline* no texto, tabelas («Baseline»; «Base» no anexo), esquema e figuras 4, 5 e 6; na primeira definição, «o termo de comparação»; `build_window_results` (nomes novos `janelas_viagens_baseline.png` e `janelas_linha_temporal_baseline.png`; `--report-figures-only` refaz também a perda); galeria sem a nota sobre o nome antigo; README, `docs/00`, `PROGRESS.md` e `handoff.md`.
- **Porquê:** «referência» confunde-se com a classe real; pedido do utilizador.
- **Texto eliminado:** todas as ocorrências de «referência» e «Ref.» ligadas ao modelo.
- **Fica como estava:** os objetivos e critérios de sucesso só mudam o nome; os registos históricos; a macro não usada `resVaModelo`; os ficheiros `*_ref.png`, já sem uso.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 253 testes; 10 páginas; 647 números de linha nas margens; sem «referênci…» no PDF.
- **Pendentes:** leitura do relatório.

### REV-073 — Galeria de viagens no repositório

- **Data:** 2026-11-26, até 00:22 WET.
- **Cor:** Verde-escuro `#006400`, RGB (0, 100, 0). Marcador no `docs/00` e no `PROGRESS.md`; sem alterações ao `.tex`.
- **O quê:** `ais.cli.build_trip_gallery` e testes; autorizações `test_trip_gallery.json` e `validation_trip_gallery.json`; pasta `viagens/` (página, 36 imagens, `proveniencia.json`); `README.md`, `docs/00` §6, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador: quem lê o repositório poder ver as previsões em cada viagem.
- **Linhas:** teste: real, baseline, J0, J50, baseline + pós-processamento; validação: real, baseline, baseline + pós-processamento. Filtro só na baseline.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** 253 testes; antes de escrever, 181 valores do teste e 108 da validação coincidem com os resultados já gravados e as viagens com o manifesto; 36 ligações de imagem resolvem; imagens revistas em folhas de conjunto. A apresentação no GitHub só se vê depois do envio.
- **Pendentes:** envio a pedido.

### REV-074 — Figura 7 com «baseline» em vez de «previsto»

- **Data:** 2026-11-26, até 00:31 WET.
- **Cor:** Vermelho-escuro `#8B0000`, RGB (139, 0, 0). Marcador no `PROGRESS.md`; no `.tex` não há alterações.
- **O quê:** `latex/figures/validacao_pior_viagem.png` com as linhas «real» e «baseline»; `build_validation_results --worst-trip-figure-only`, autorização `validation_report_figure_baseline.json` e um teste; README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador: a figura ainda não usava o nome do modelo.
- **Correspondência no LaTeX:** **atualizado** (só a figura).
- **Validação:** 254 testes; relatório com 10 páginas; 647 números de linha nas margens; página 8 revista em imagem.
- **Pendentes:** leitura do relatório.

### REV-075 — Legendas das Figuras 3 e 8 sem tapar o gráfico

- **Data:** 2026-11-26, até 00:38 WET.
- **Cor:** Azul-noite `#191970`, RGB (25, 25, 112). Marcador no `PROGRESS.md`; no `.tex` não há alterações.
- **O quê:** Figura 3 (`posproc_janela.png`): legenda no canto superior direito. Figura 8 (`posproc_resultados.png`): legenda no canto superior direito do painel dos segmentos, com o eixo alargado à direita; `build_postproc_results --results-figure-only`; README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador: a legenda tapava uma barra e ficava no meio do gráfico.
- **Correspondência no LaTeX:** **atualizado** (só as figuras).
- **Validação:** 254 testes; as duas figuras e as páginas 4 e 9 revistas em imagem; 10 páginas; 647 números de linha nas margens. A Figura 3 usa dados sintéticos; a 8 usa só os resumos guardados.
- **Pendentes:** leitura do relatório.

### REV-076 — Legenda da Tabela 6 explica «otimista»

- **Data:** 2026-11-26, até 00:45 WET.
- **Cor:** Verde-mar `#2E8B57`, RGB (46, 139, 87). Marcador no `PROGRESS.md`; no `.tex` o texto ficou **preto**, por instrução do utilizador só para esta revisão.
- **O quê:** em `latex/relatorio_pt.tex`, legenda da Tabela 6: «Métricas por ponto e por classe no treino e no teste. Os valores do teste são otimistas, porque este conjunto serviu para escolher as épocas e os limiares. Base: *baseline*.»; `AGENTS.md` §8 (exceção), README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** o utilizador perguntou o que queria dizer «(otimista)» e aceitou a legenda proposta.
- **Texto eliminado:** «(otimista)».
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 10 páginas, sem referências em falta; 647 números de linha nas margens; páginas 8 e 9 revistas em imagem. Testes não repetidos (sem alterações a código).
- **Pendentes:** leitura do relatório.

### REV-077 — Galeria de viagens em LaTeX e PDF

- **Data:** 2026-11-26, até 00:50 WET.
- **Cor:** Orquídea escura `#9932CC`, RGB (153, 50, 204). Marcador no `PROGRESS.md`; o documento novo fica a preto, por seguir o estilo da página que o utilizador pediu para converter.
- **O quê:** `ais.cli.build_trip_gallery_pdf` e testes; `viagens/galeria_viagens.tex` e `viagens/galeria_viagens.pdf` (A4, 12 páginas); `AGENTS.md` §8 (segundo documento LaTeX), README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador: guardar a galeria em LaTeX e PDF, para poder enviá-la ao professor.
- **Como:** conversão da página `viagens/README.md`, com os mesmos textos, tabelas e imagens; autor e filiação iguais aos do relatório. Não lê dados, previsões nem resultados.
- **Correspondência no LaTeX:** **atualizado** (documento novo); o relatório não muda.
- **Validação:** 256 testes; 12 páginas, 36 viagens; páginas revistas em imagem.
- **Pendentes:** envio a pedido.

### REV-078 — Anexo B com a ligação para a galeria

- **Data:** 2026-11-26, até 01:01 WET.
- **Cor:** Azul-vivo `#1F6FEB`, RGB (31, 111, 235). No `.tex`, em `\revtext{rev078}`.
- **O quê:** em `latex/relatorio_pt.tex`: «Anexo B: galeria de viagens», com a descrição e a ligação `https://github.com/DinisRosa/IACH-AIS-Project_4/blob/main/viagens/galeria_viagens.pdf`; uma frase em «Janelas e sobreposição (RQ1)» a remeter para o anexo; em «Divisão dos dados», as três utilizações das anotações da validação passam a «para medir», com a indicação de que depois serviram para figuras. README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador (se fosse boa ideia). A galeria **não** foi incorporada no relatório: as suas 12 páginas levariam o relatório acima do máximo de 15. A frase da validação ficaria incompleta ao citar a galeria.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 10 páginas, sem referências em falta; 662 números de linha nas margens; ligação presente no PDF; endereço público respondeu 200 sem autenticação. Testes não repetidos (sem alterações a código).
- **Quarta correção (23:27 WET), a pedido:** a declaração do guia passa a «Escrevi este guia com a ajuda de inteligência artificial […]: parte do texto é minha e o resto foi gerado pelo agente», coerente com a nota do Anexo B.
- **Pendentes:** envio a pedido; leitura do relatório.
- **Complemento (01:04 WET, mesma revisão):** a pedido do utilizador, o texto desta revisão passou a **preto** (Anexo B e as duas frases ligadas); retirados `\definecolor{rev078}` e os `\revtext{rev078}`. 10 páginas; página 9 revista.

### REV-079 — E-mail do autor no relatório (alteração do utilizador)

- **Data:** 2026-11-26, alterado às 01:02 WET; registado até 01:03 WET.
- **Cor:** Vermelho-tijolo `#B22222`, RGB (178, 34, 34). Marcador no `PROGRESS.md`; no `.tex` o texto ficou como o utilizador o escreveu (preto).
- **O quê:** no bloco do autor de `latex/relatorio_pt.tex`, o endereço de e-mail passou a ser o institucional (`@student.uc.pt`). README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** alteração feita pelo próprio utilizador, que pediu para a incluir no commit.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 10 páginas, sem referências em falta; 662 números de linha nas margens; página 1 revista em imagem.
- **Pendentes:** envio a pedido.

### REV-080 — Figura 8 antes dos anexos

- **Data:** 2026-11-26, até 01:08 WET.
- **Cor:** Castanho-avermelhado `#A52A2A`, RGB (165, 42, 42). Marcador no `PROGRESS.md`; no `.tex` só mudou a disposição, sem texto novo.
- **O quê:** em `latex/relatorio_pt.tex`: o bloco da Figura 8 passou para antes da subsecção «Filtro temporal (RQ2)»; parâmetros dos elementos flutuantes para admitir mais figuras no topo das páginas; a Tabela 6 e a legenda ficam inseparáveis. README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** pedido do utilizador: a Figura 8 parecia pertencer ao Anexo A. A Tabela 6 **pertence** ao Anexo A (os resultados remetem para lá as métricas por classe) e mantém-se nele.
- **Resultado:** Figura 8 na página 8; Anexo A começa na página 9, com a Tabela 6 antes do Anexo B.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** oito variantes comparadas numa cópia temporária; 10 páginas, sem referências em falta; 662 números de linha nas margens; as 10 páginas revistas em imagem.
- **Pendentes:** envio a pedido; leitura do relatório.

### REV-081 — Página 6 aliviada

- **Data:** 2026-11-26, até 01:16 WET.
- **Cor:** Azul-cadete `#5F9EA0`, RGB (95, 158, 160). Marcador no `PROGRESS.md`; no `.tex` só mudou a disposição, sem texto novo.
- **O quê:** em `latex/relatorio_pt.tex`, `\textfraction` de 0,05 para 0,25 e a Figura 6 a 80 % da largura (era 85 %). README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** observação trazida pelo utilizador: a página 6 tinha duas figuras e três tabelas com muito pouco texto.
- **Resultado:** as Tabelas 3 e 4 passam para a página 7; a Tabela 5 junta-se à Figura 8 na página 8.
- **Não aplicado:** a segunda observação (anexos depois das referências). O modelo oficial do IJCAI manda pôr os anexos **antes** das referências (confirmado no `ijcai27.tex` do kit de autor em ijcai.org; o kit de 2026 não foi consultado). Ficou uma pré-visualização alternativa, fora do repositório, para o utilizador comparar com o enunciado.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** variantes comparadas numa cópia temporária; 10 páginas, sem referências em falta; 662 números de linha nas margens; páginas 6 a 9 revistas.
- **Pendentes:** decisão sobre a ordem dos anexos; envio a pedido.

### REV-082 — Anexos depois das referências

- **Data:** 2026-11-26, até 01:22 WET.
- **Cor:** Castanho-madeira `#6B4226`, RGB (107, 66, 38). Marcador no `PROGRESS.md`; no `.tex` só mudou a ordem, sem texto novo.
- **O quê:** em `latex/relatorio_pt.tex`, o bloco dos anexos A e B passou para depois das referências e começa numa página nova. README, `PROGRESS.md` e `handoff.md`.
- **Porquê:** escolha do utilizador, informado de que as instruções do IJCAI (2019 e kit de 2027; as de 2026 não foram lidas) põem os anexos antes das referências. O enunciado não está no projeto e não foi visto.
- **Resultado:** referências a terminar o texto principal na página 9; anexos na página 10.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** 10 páginas, sem referências em falta; 662 números de linha nas margens; ligação da galeria presente; páginas 8 a 10 revistas.
- **Pendentes:** envio a pedido; leitura do relatório.

### REV-083 — Handoff e documentos para uma nova conversa

- **Data:** 2026-11-26, até 01:28 WET.
- **Cor:** Verde-musgo `#4B6F44`, RGB (75, 111, 68). Marcador no `docs/00` e no `PROGRESS.md`; sem alterações ao `.tex`.
- **O quê:** `handoff.md` reescrito de raiz; `PROGRESS.md` (estado, acessos, decisões, pendências, artefactos), `README.md` e `docs/00` §1, §4 e §6 alinhados com as REV-069 a REV-082.
- **Porquê:** pedido do utilizador, para continuar noutra conversa.
- **Correspondência no LaTeX:** **não aplicável**.
- **Validação:** 256 testes; relatório do zero com 10 páginas; galeria conferida; ligação do Anexo B 200; contagens de acessos tiradas de `results/access_log.jsonl`.
- **Pendentes:** leitura do relatório.

### REV-084 — Documento de comparação dos fluxos de trabalho com agentes

- **Data:** 2026-11-26, 01:40 a 02:15 WET.
- **Cor:** Azul-aço-escuro `#1F4E79`, RGB (31, 78, 121). No `.tex` novo, todo o corpo leva esta cor (`\definecolor{rev084}`; equivale a `\revtext{rev084}{...}` no documento inteiro). Marcador no `PROGRESS.md` e em `investigacao_agentes/README.md`.
- **O quê:** pasta nova `investigacao_agentes/` com `comparacao_workflows.tex` e `.pdf` (18 páginas), `kit/` (modelos de AGENTS, handoff, PROGRESS e checklist de arranque), `scripts/metricas_git.py` e `gerado/` (métricas, macros e figuras). `AGENTS.md` §8 passa a listar o documento; `README.md`, `PROGRESS.md` e `handoff.md` atualizados.
- **Porquê:** pedido do utilizador: comparar as quatro tentativas (IACH-AIS-Project, _2, _3 e _4) quanto a comunicação com o agente, segurança, fiabilidade e memória, e tirar lições para projetos futuros. Decisões do utilizador: só os repositórios GitHub como fonte (só leitura); pasta `investigacao_agentes/`; relatório completo em português de Portugal com resumo em inglês; público: o autor, o docente e o público geral; kit com modelos em anexo e em ficheiros; métricas por script versionado; quatro subagentes Opus; revisão com cor; declarar que o documento foi gerado com IA; commit e envio no fim.
- **Correspondência no LaTeX:** **atualizado** (documento novo; o relatório `latex/relatorio_pt.tex` não muda).
- **Validação:** métricas regeneradas a partir de clones dos quatro repositórios (P4 em `0337bfa`); afirmações centrais dos subagentes verificadas por amostragem (trailers, `/tmp/opencode` na auditoria de P2, arquivo de dados em P1, «terceira utilização» do `validation` em P4); `pdflatex` duas vezes sem erros nem referências em falta; páginas revistas em imagem. Testes do projeto não executados (código do projeto não mudou).
- **Limitações:** ferramenta de cada tentativa deduzida dos vestígios; sem acesso às conversas; clones e ficheiros temporários apagados no fim, a pedido do utilizador.
- **Pendentes:** leitura do documento pelo utilizador.

### REV-085 — Texto da comparação dos fluxos a preto

- **Data:** 2026-11-26, 02:15 WET.
- **Cor:** Cinzento-grafite `#3C3C3C`, RGB (60, 60, 60). Marcador no `PROGRESS.md`; no `.tex` o texto passa a preto, a pedido do utilizador (como na REV-072), e esta revisão não leva cor.
- **O quê:** `investigacao_agentes/comparacao_workflows.tex` deixa de pôr o corpo na cor da REV-084; a cor fica só nas molduras das caixas. PDF recompilado.
- **Porquê:** pedido do utilizador, para ler mais facilmente.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** `pdflatex` duas vezes sem erros; 18 páginas; página revista em imagem.
- **Pendentes:** leitura do documento pelo utilizador.

### REV-086 — Comparação dos fluxos em estilo académico

- **Data:** 2026-11-26, 02:28 WET.
- **Cor:** Bronze `#8C6D1F`, RGB (140, 109, 31). Marcador no `PROGRESS.md` e em `investigacao_agentes/README.md`; no `.tex` o texto fica a preto, mantendo o pedido do utilizador da REV-085.
- **O quê:** `investigacao_agentes/comparacao_workflows.tex` reescrito nas partes finais: as secções 4 a 8 (comparação, balanço, lições, kit, limitações) passam a uma secção de comparação em prosa com uma só tabela-síntese, uma secção de Discussão (fatores da conclusão de P4, problemas que persistiram, implicações para projetos futuros, limitações) e uma Conclusão. Caixas retiradas (também as sínteses da secção 3, agora parágrafos), marcas [facto]/[dedução] substituídas por texto, títulos das tentativas simplificados e a tabela de regras de P4 com legenda. Conteúdo mantido. PDF com 17 páginas.
- **Porquê:** pedido do utilizador: o conteúdo estava bom, mas a parte final, com muitas caixas, listas e tabelas, parecia artificial e pouco académica.
- **Correspondência no LaTeX:** **atualizado**.
- **Validação:** `pdflatex` duas vezes sem erros, avisos de referências nem linhas fora da margem; páginas revistas em imagem.
- **Pendentes:** leitura do documento pelo utilizador.

### REV-087 — Guia de desenvolvimento

- **Data:** 2026-11-26, 02:41 WET.
- **Cor:** Verde-garrafa `#1B5E20`, RGB (27, 94, 32). Marcador no `PROGRESS.md`; no `.tex` o texto fica a preto, a pedido do utilizador («Podes fazer o texto a preto»).
- **O quê:** pasta nova `guia_desenvolvimento/` com `guia_desenvolvimento.tex` e `.pdf` (10 páginas): o que é, o que faz e porque existe cada pasta e ficheiro do projeto (raiz, `docs/`, `data/`, `manifests/`, `src/ais/phase1` e `cli/`, `configs/`, `tests/`, `results/`, `latex/`, `viagens/`, `investigacao_agentes/`, ficheiros locais), com o fluxo de dados e como retomar. `AGENTS.md` §8, `README.md`, `PROGRESS.md` e `handoff.md` atualizados.
- **Porquê:** pedido do utilizador: um guia de desenvolvimento, em estilo académico, para quem retome o projeto.
- **Correspondência no LaTeX:** **atualizado** (documento novo; o relatório não muda).
- **Validação:** descrições tiradas dos ficheiros versionados (documentação, docstrings, cabeçalhos das macros, configurações) e da listagem dos nomes das pastas locais, sem abrir dados nem PDF; figuras usadas no relatório conferidas com os `\includegraphics` (8 de 20); `pdflatex` duas vezes sem erros nem linhas fora da margem; páginas revistas em imagem.
- **Pendentes:** leitura do guia pelo utilizador.

### REV-088 — Notebook de reprodução e modelos congelados

- **Data:** 2026-11-30, 13:25 a 13:45 WET.
- **Cor:** Petróleo-escuro `#006D77`, RGB (0, 109, 119). Marcador em `docs/00` §6 e no `PROGRESS.md`; no guia o texto fica a preto (regra do guia).
- **O quê:** `reproducao.ipynb` (executado) e `src/ais/reproduce.py`; `modelos/` (três checkpoints congelados, `modelos.json`, `resultados_de_referencia.json`), preparado por `ais.cli.export_reference`; `configs/authorizations/reproducao.json`; `tests/test_reproduce.py`; `jupyterlab` e `torch` para macOS no `requirements.txt`; Python 3.12 ou mais recente.
- **Porquê:** pedido do utilizador: o professor correr o projeto e ver os mesmos resultados.
- **Decisões do utilizador (2026-11-30):** versionar os modelos congelados; o notebook pode voltar a ler o `test` e o `validation`.
- **Ficheiros e secções afetados:** os acima, `AGENTS.md` §3 e §6, `docs/00` §6, `.gitignore`, `analyze_error_runs.py` (tabela de cobertura passou a função).
- **Correspondência no LaTeX:** **pendente** no relatório (não menciona o notebook; falta decidir se se acrescenta e com que cor); **atualizado** no guia.
- **Validação:** notebook executado no projeto e num clone limpo (com o CSV copiado): 15 551 valores e 13 números do relatório iguais aos originais. Repetição do treino: pesos idênticos em J0 e J50 (até à época congelada) e na baseline até à época 5. Testes: 265 a passar (num clone sem dados, 264 e 1 saltado). Não testados: instalação num ambiente novo, descarga pelo notebook, treino completo da baseline (162 épocas), Windows, macOS e outra máquina.
- **Pendentes:** nenhum desta revisão.

### REV-089 — Arrumação do repositório para entrega

- **Data:** 2026-11-30, 13:30 a 13:45 WET.
- **Cor:** Violeta `#5D3A9B`, RGB (93, 58, 155). Marcador no `PROGRESS.md`; no guia o texto fica a preto; no relatório muda só um comentário, sem texto para colorir.
- **O quê:** `handoff.md`, `PROGRESS.md`, `REVISION_LOG.md`, `guia_desenvolvimento/` e `investigacao_agentes/` passam para `processo/`; saem 12 figuras sem uso, `latex/proposta_pt.pdf`, `benchmark_training_speed`, `diagnostic_fit_3_trips`, `plot_diagnostic_3trips`, `plot_phase1_run`, `configs/phase1_run1.json` e `phase1_final.json`; `run_phase1_training` usa `phase1_select.json` por omissão; README reescrito; `latex/relatorio_pt.pdf` versionado; guia atualizado.
- **Porquê:** pedido do utilizador: repositório pronto a entregar ao professor.
- **Decisões do utilizador (2026-11-30):** juntar os ficheiros do trabalho com agentes numa pasta; retirar o que não se usa, com etiqueta.
- **Correspondência no LaTeX:** **atualizado** (guia; comentário no relatório).
- **Validação:** etiqueta local `antes-da-entrega` no estado anterior; referências aos ficheiros retirados procuradas no código, testes e relatório; 265 testes; relatório recompilado (10 páginas, sem `??`); guia recompilado (10 páginas) e revisto em imagem.
- **Pendentes:** envio para o GitHub (com a etiqueta), a pedido.

### REV-090 — Instruções de uso e de teste no README e no guia

- **Data:** 2026-11-30, 13:41 a 13:45 WET.
- **Cor:** Castanho-escuro `#7B3F00`, RGB (123, 63, 0). Marcador no `PROGRESS.md`; no `.tex` do guia o texto fica a preto (regra do guia).
- **O quê:** `README.md` passa a explicar como o projeto funciona, como instalar, como testar (notebook em Jupyter, VS Code ou linha de comandos; testes automáticos), como usar um modelo em Python e os problemas frequentes. Guia: secções novas «Como o projeto funciona» e «Como usar e testar o projeto»; os números do modelo vêm das macros de `latex/generated/resultados.tex`. PDF recompilado (12 páginas).
- **Porquê:** pedido do utilizador.
- **Correspondência no LaTeX:** **atualizado** (guia); o relatório não muda.
- **Validação:** exemplo em Python do README executado (só treino); comando `nbconvert --to html` executado, com «RESULTADOS REPRODUZIDOS»; ligações relativas do README existentes; 265 testes; `pdflatex` sem erros nem linhas fora da margem, páginas novas revistas em imagem. Não testados: instalação num ambiente novo, Windows, macOS, VS Code.
- **Pendentes:** nenhum; envio das REV-088 a REV-090 pedido a 2026-11-30, 13:47 WET.

### REV-091 — Código de `src/ais/` dividido em pastas por parte do trabalho

- **Data:** 2026-11-30, 15:23 a 15:32 WET.
- **Cor:** Ameixa `#6A1B4D`, RGB (106, 27, 77). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia); no relatório muda só um comentário, sem texto para colorir.
- **O quê:** `src/ais/phase1/`, `src/ais/cli/` e `src/ais/reproduce.py` passam a dez pastas: `divisao_dados`, `limpeza_dados`, `cnn_comum`, `modelo_baseline`, `modelo_janelas` (J0 e J50), `avaliacao`, `medicao_final`, `pos_processamento`, `galeria_viagens` e `reproducao`. `run_phase1_training` passa a `train_baseline` e `run_window_training` a `train_windows`. Um `README.md` em `src/ais/` (com a tabela dos nomes antigos e novos) e um em cada pasta. Imports do código, dos testes e de `reproducao.ipynb`; `README.md` (secção «Código»), `AGENTS.md` §3, `docs/00`, `docs/01`, comentário do `relatorio_pt.tex` e guia (secção «Código», árvore, exemplo; 13 páginas).
- **Porquê:** pedido do utilizador: perceber que ficheiro pertence a que parte do trabalho e o que faz.
- **Decisões do utilizador (2026-11-30):** aceitou a proposta: J0 e J50 na mesma pasta (o código é o mesmo, só muda a configuração); nomes das pastas em português sem acentos; nomes dos ficheiros e funções em inglês.
- **Fica com os nomes antigos, de propósito:** os ficheiros gerados que registam o comando usado (`latex/generated/`, `viagens/`, `configs/*protocol*.json`, `modelos/resultados_de_referencia.json`) e as entradas anteriores destes registos.
- **Correspondência no LaTeX:** **atualizado** (guia; comentário no relatório, sem efeito no PDF).
- **Validação:** etiqueta local `antes-reorganizacao-src` no estado anterior; `git mv` (histórico mantido); 265 testes; os 42 módulos importam; os 10 programas com argparse respondem a `--help`; exemplo do README executado (só treino); `reproducao.ipynb` executado numa cópia, com «RESULTADOS REPRODUZIDOS» (15 551 valores e 13 números; leituras do `test` e do `validation` ao abrigo de `reproducao.json`, registadas); guia compilado sem avisos e revisto em imagem. Não executados: os programas de treino e de resultados (precisam de `results/` ou de conjuntos reservados).
- **Pendentes:** nenhum. Enviado a pedido do utilizador (2026-11-30, 15:31 WET), com a etiqueta.

### REV-092 — Relatório com o nome `relatorio_IAHC_DINIS_ROSA`

- **Data:** 2026-11-30, 15:52 a 16:00 WET.
- **Cor:** Verde-pinho `#2E6B5E`, RGB (46, 107, 94). Marcador no `PROGRESS.md`; no relatório muda só o comentário da primeira linha, sem texto para colorir; no guia o texto fica a preto (regra do guia).
- **O quê:** `latex/relatorio_pt.tex` passa a `latex/relatorio_IAHC_DINIS_ROSA.tex` e a cópia de entrega `latex/relatorio_pt.pdf` a `latex/relatorio_IAHC_DINIS_ROSA.pdf` (`git mv`). Como o PDF toma o nome do `.tex`, qualquer compilação (vigilante, editor ou `pdflatex`) gera `relatorio_IAHC_DINIS_ROSA.pdf`. Referências atualizadas em `README.md`, `AGENTS.md` §8, `docs/00`, `docs/01`, `reproducao.ipynb`, guia, handoff, estado do `PROGRESS.md`, `build_trip_gallery.py` (ligação da página da galeria) e `latex/watch_latex.sh` (local). `viagens/README.md` corrigido só na ligação, igual ao que o programa atualizado escreve, e `viagens/galeria_viagens.tex`/`.pdf` gerados de novo por `build_trip_gallery_pdf` (não lê dados).
- **Porquê:** pedido do utilizador, com o mesmo padrão de `proposta_IAHC_DINIS_ROSA.pdf`. Decisão do utilizador: sem acento.
- **Correspondência no LaTeX:** **atualizado** (nome do ficheiro; conteúdo do relatório igual).
- **Validação:** `watch_latex.sh --once`: 10 páginas, sem `??`, texto extraído idêntico ao do PDF anterior; galeria gerada de novo; guia compilado (13 páginas, sem avisos); 265 testes. As entradas antigas dos registos mantêm o nome antigo.
- **Pendentes:** nenhum.

### REV-093 — O `.tex` volta a `relatorio_pt.tex`; o PDF mantém `relatorio_IAHC_DINIS_ROSA.pdf`

- **Data:** 2026-11-30, 16:00 a 16:01 WET.
- **Cor:** Bordô `#8E3B46`, RGB (142, 59, 70). Marcador no `PROGRESS.md`; no relatório muda só o comentário do topo, sem texto para colorir; no guia o texto fica a preto (regra do guia).
- **O quê:** `latex/relatorio_IAHC_DINIS_ROSA.tex` volta a `latex/relatorio_pt.tex` (`git mv`), com um comentário no topo a indicar o nome do PDF. O nome do PDF passa a vir da opção `-jobname=relatorio_IAHC_DINIS_ROSA` do `pdflatex`, usada pelo vigilante `latex/watch_latex.sh` (local) e pelos comandos do `README.md` (o `bibtex` usa o mesmo nome). Referências ao `.tex` em `README.md`, `AGENTS.md`, `docs/00`, `docs/01`, guia, handoff, `PROGRESS.md`, `build_trip_gallery.py` e `viagens/README.md` (ligação); galeria gerada de novo.
- **Porquê:** pedido do utilizador: o `.tex` deve manter o nome `relatorio_pt.tex`; só o PDF muda de nome (REV-092).
- **Limitação:** compilar o `.tex` sem `-jobname` (por exemplo, num editor com a configuração por omissão) gera `relatorio_pt.pdf`. O `latexmk` não está instalado, por isso não se acrescentou um `latexmkrc`.
- **Correspondência no LaTeX:** **atualizado** (nome do ficheiro e comentário; conteúdo do relatório igual).
- **Validação:** `watch_latex.sh --once`: `latex/build/` só com `relatorio_IAHC_DINIS_ROSA.pdf`, 10 páginas, sem `??`, texto igual ao anterior; galeria gerada de novo; guia com 13 páginas sem avisos; 265 testes.
- **Pendentes:** nenhum. Enviado a pedido do utilizador (2026-11-30, 16:02 WET; `5a57bcc`).

### REV-094 — Notebook `src/pipeline.ipynb`: o projeto a correr, passo a passo

- **Data:** 2026-11-30, 16:05 a 16:30 WET.
- **Cor:** Índigo `#3949AB`, RGB (57, 73, 171). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia); o relatório não muda.
- **O quê:** notebook novo `src/pipeline.ipynb` (executado), que percorre o projeto pela ordem em que foi feito: dados (CSV do Zenodo), divisão, limpeza e recálculo (com exemplo), entrada e rede, treino da baseline, J0 e J50 (por omissão, `TREINAR = False`, mostra a função e o programa de treino, diz que não treina e usa `modelos/`; com `True` treina só com o treino e usa o modelo novo), comparação dos três no `test` com a regra do protocolo, medição final no `validation`, janela gaussiana e filtro, e gráfico de uma viagem escolhida em `VIAGEM`. Funções em `src/ais/reproducao/pipeline.py`; `reproduce.py` passa a ter `train_like_frozen` (o treino, separado da comparação em `retrain`) e a aceitar o ficheiro de autorização em `check_reserved_access` e `prepare_split`. Autorização nova `configs/authorizations/pipeline.json`; `tests/test_pipeline.py` (7 testes). `README.md` (secção nova e tabelas), `AGENTS.md` §3, `src/ais/README.md`, `src/ais/reproducao/README.md` e guia (secção nova, árvore, ficheiros, autorizações, testes).
- **Porquê:** pedido do utilizador: um notebook que mostre o projeto a correr, passo a passo, e não só a conferência dos números com os originais (`reproducao.ipynb`, que se mantém).
- **Decisões do utilizador (2026-11-30):** manter os dois notebooks; o pipeline fica em `src/`; o pipeline pode ler `test` e `validation` nas mesmas condições do `reproducao.json` («Sim, mesmas condições»); a viagem escolhe-se numa variável; interruptor de treino desligado por omissão.
- **Correspondência no LaTeX:** **atualizado** (guia); o relatório não muda (continua sem mencionar os notebooks).
- **Validação:** pipeline executado do princípio ao fim (24 s): números iguais aos do relatório (teste 94,68 %, validação 94,42 %, filtro 94,84 %, segmentos de pesca 486 → 32); figuras revistas; caminho `TREINAR = True` experimentado no J50 (1 min; pesos iguais aos guardados; o modelo novo passa a ser o usado); `reproducao.ipynb` executado de novo numa cópia; 272 testes; guia com 13 páginas sem avisos, revisto em imagem. Leituras do `test` e do `validation` registadas com as autorizações do pipeline e da reprodução. Não testado: `TREINAR = True` na baseline (10 a 25 min) e o notebook noutro editor que não o `nbconvert`.
- **Pendentes:** nenhum. Enviado a pedido do utilizador (2026-11-30, 16:32 WET; `6667dcf`).

### REV-095 — Testes divididos nas mesmas pastas que o código

- **Data:** 2026-11-30, 16:40 a 16:50 WET.
- **Cor:** Laranja-queimado `#BF5B04`, RGB (191, 91, 4). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia); o relatório não muda.
- **O quê:** os 26 ficheiros de `tests/` passam a dez subpastas com os nomes das de `src/ais/` (`divisao_dados`, `limpeza_dados`, `cnn_comum`, `modelo_baseline`, `modelo_janelas`, `avaliacao`, `medicao_final`, `pos_processamento`, `galeria_viagens`, `reproducao`), cada teste na pasta do código que testa (`git mv`). `test_integration_phase1.py` passa a `cnn_comum/test_integration.py`. Seis testes sobem mais uma pasta para encontrar a raiz (`parents[2]`). Novo `tests/README.md` com o que testa cada ficheiro; guia (secção «Testes» e árvore) e `README.md` (estrutura e etiqueta) atualizados. Sem `__init__.py` nas pastas (nomes de ficheiro únicos).
- **Porquê:** pedido do utilizador: fazer em `tests/` o mesmo que em `src/ais/` (REV-091).
- **Decisões do utilizador (2026-11-30):** aceitou a proposta, incluindo `test_access_policy` em `cnn_comum/` (testa `load_training_data`) e `test_reserved_access` em `avaliacao/` (seis dos nove testes são sobre acesso e regras de escolha).
- **Correspondência no LaTeX:** **atualizado** (guia); o relatório não muda.
- **Validação:** etiqueta local `antes-reorganizacao-tests`; pytest recolhe os mesmos 272 testes antes e depois e todos passam, sem nenhum saltado (o que lê três viagens de treino correu com o caminho novo); guia com 13 páginas sem avisos, revisto em imagem.
- **Pendentes:** nenhum. Enviado a pedido do utilizador (2026-11-30, 16:53 WET; `7f7c3d7`, com a etiqueta).

### REV-096 — Os três documentos LaTeX em `latex/`, um por subpasta

- **Data:** 2026-11-30, 16:55 a 17:00 WET.
- **Cor:** Verde-azulado `#00796B`, RGB (0, 121, 107). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia); no relatório muda só um comentário, sem texto para colorir.
- **O quê:** `latex/` passa a ter três subpastas (`git mv`): `relatorio/` (`relatorio_pt.tex`, `relatorio_IAHC_DINIS_ROSA.pdf`, `references.bib`, `figures/`, `generated/`, `FormattingGuidelines-IJCAI-ECAI-26/` e `proposta_IAHC_DINIS_ROSA.pdf`, sem alterar o conteúdo; `build/` e `watch_latex.sh`, locais, também), `guia_desenvolvimento/` e `investigacao_agentes/` (a pasta inteira, com o kit e o script, vindas de `processo/`). Caminhos atualizados nos programas que escrevem macros e figuras e em `reproduce.py` (`latex/relatorio/generated`, `latex/relatorio/figures`), em `build_trip_gallery.py`, `.gitignore` (auxiliares em `latex/**/`), notebooks, `README.md` (estrutura, secção nova «A pasta `latex/`», compilar), `AGENTS.md` §8, `docs/00`, `docs/01`, READMEs de `src/ais/`, guia (árvore, secção do relatório, investigação), README da investigação, handoff e estado do `PROGRESS.md`. Galeria gerada de novo (ligação ao `.tex`). Os cabeçalhos das macros geradas e os modelos do kit mantêm-se.
- **Porquê:** pedido do utilizador: todos os LaTeX na mesma pasta, divididos em três subpastas.
- **Decisões do utilizador (2026-11-30):** nomes `relatorio/`, `guia_desenvolvimento/` e `investigacao_agentes/`; a investigação vai inteira; a proposta vai para `latex/relatorio/`. A galeria (`viagens/galeria_viagens.tex`) fica onde está: o relatório liga para o seu PDF no GitHub.
- **Correspondência no LaTeX:** **atualizado** (guia; comentário do relatório).
- **Validação:** etiqueta local `antes-reorganizacao-latex`; relatório com `watch_latex.sh --once` na pasta nova (10 páginas, sem `??`, texto igual ao anterior); guia (13 páginas, sem avisos, revisto em imagem); investigação (17 páginas, texto igual ao do PDF versionado, que se manteve); `.gitignore` confirmado (`build/`, vigilante e auxiliares ignorados); 272 testes; `reproducao.ipynb` executado numa cópia.
- **Pendentes:** envio para o GitHub, só a pedido.

### REV-097 — Pastas juntas em `codigo/` e `documentacao/`; lista da bibliografia

- **Data:** 2026-11-30, 17:52 a 18:05 WET.
- **Cor:** Verde-oliva `#558B2F`, RGB (85, 139, 47). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia); no relatório mudam só comentários, sem texto para colorir.
- **O quê:** `git mv` de `src/`, `tests/`, `configs/`, `manifests/` e `modelos/` para `codigo/`, e de `latex/` e `processo/` para `documentacao/`; `docs/00_projeto_e_decisoes.md` e `docs/01_dados_e_preparacao.md` para `documentacao/processo/`; `docs/bibliografia/` (local) para `documentacao/bibliografia/`, com um `README.md` novo e versionado que lista os 16 PDF (título, autores, ano, onde saiu, chave no `references.bib` e se o relatório o cita); `docs/` deixa de existir. Raiz do projeto nos programas `parents[3]` → `parents[4]` (testes `parents[2]` → `parents[3]`) e caminhos com `codigo/` ou `documentacao/` no código, testes, configurações de treino, notebooks, `pyproject.toml`, `.gitignore` (PDF da bibliografia ignorados, `README.md` não), `README.md` (estrutura com as tabelas de `codigo/` e `documentacao/`, nova etiqueta), `AGENTS.md` (§1, estrutura), `CLAUDE.md`, READMEs das pastas, `00`, `01`, README da investigação, guia (árvore, secção «Documentação (`documentacao/`)», etiqueta) e comentários do relatório. Galeria gerada de novo a partir da página (muda a ligação ao `.tex`). Linhas históricas mantêm os caminhos de então.
- **Porquê:** pedido do utilizador: menos pastas na raiz, uma para código e testes e outra para documentação e LaTeX; a seguir, `00` e `01` em `processo/`, a bibliografia em `documentacao/bibliografia/` e uma lista dos artigos, porque os PDF não vão para o GitHub.
- **Decisões do utilizador (2026-11-30):** aceitou o plano: `manifests/`, `modelos/` e `configs/` em `codigo/`; `processo/` em `documentacao/`; `results/`, `data/` e `viagens/` na raiz (a ligação do Anexo B; `results/` fora do git e com caminhos antigos guardados).
- **Correspondência no LaTeX:** **atualizado** (guia; comentários do relatório).
- **Validação:** etiqueta local `antes-reorganizacao-pastas`; 272 testes; import dos 53 módulos e `--help` dos 10 programas; `reproducao.ipynb` numa cópia («RESULTADOS REPRODUZIDOS», 15 551 e 13); `codigo/src/pipeline.ipynb` numa cópia, sem erros; relatório com `watch_latex.sh --once` (10 páginas, sem `??`, texto igual ao PDF de entrega); guia (14 páginas, sem avisos, revisto em imagem); investigação (17 páginas, texto igual; o PDF versionado manteve-se); galeria (12 páginas, texto igual salvo a ligação).
- **Pendentes:** envio para o GitHub, só a pedido.

### REV-098 — Descarga automática dos dados no pipeline

- **Data:** 2026-11-30, 18:08 a 18:17 WET.
- **Cor:** Castanho-escuro `#4E342E`, RGB (78, 52, 46). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia).
- **O quê:** `get_dataset` em `codigo/src/ais/reproducao/reproduce.py` passa a dizer se usa o CSV existente ou o descarrega, mostra o progresso, cria `data/` e, numa falha, apaga o `.part` e explica a descarga à mão; dois testes em `codigo/tests/reproducao/test_reproduce.py`. `codigo/src/pipeline.ipynb`: a primeira célula põe `codigo/src/` no caminho do Python (não é preciso instalar o pacote) e o texto do início e do passo 1 explica que basta o repositório e o ambiente. Documentação: `README.md` (secção do pipeline e problemas frequentes), guia (subsecção do pipeline), `codigo/src/ais/reproducao/README.md`.
- **Porquê:** pedido do utilizador: quem abre o pipeline não deve ter de procurar o CSV; se não existir, descarrega-se e criam-se as pastas.
- **Decisões:** Zenodo em vez do Kaggle (fonte original; a API do Kaggle exige conta e chave), explicado ao utilizador.
- **Correspondência no LaTeX:** **atualizado** (guia).
- **Validação:** clone limpo sem `data/` nem `results/`: descarga real do Zenodo, MD5 confirmado, pastas criadas, pipeline sem erros (2 min 32 s), saídas iguais às anteriores do passo 2 em diante; 274 testes; guia (14 páginas, sem avisos).
- **Pendentes:** envio só a pedido; o `README.md` tinha no disco uma alteração alheia (blocos de comandos juntos), deixada fora do commit.

### REV-099 — De onde vêm as funções do pipeline

- **Data:** 2026-11-30, 18:18 a 18:24 WET.
- **Cor:** Violeta `#6A4C93`, RGB (106, 76, 147). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia).
- **O quê:** `codigo/src/pipeline.ipynb` ganha, no início, a secção «De onde vêm as funções» (três níveis: `rp.…` de `reproduce.py`, funções da reprodução partilhadas com `reproducao.ipynb`; `pl.…` de `pipeline.py`, só do pipeline; o código do projeto nas outras pastas de `ais/`) e, no fim de cada passo, uma linha **Funções:** com as funções chamadas, o ficheiro e as pastas do projeto que usam. `README.md` (secção do pipeline), guia (subsecção do pipeline) e `codigo/src/ais/reproducao/README.md` dizem o mesmo.
- **Porquê:** pedido do utilizador: perceber que funções como `get_dataset` não são o método do projeto mas da sua reprodução, e onde ver como se faz cada passo (por exemplo a descarga).
- **Correspondência no LaTeX:** **atualizado** (guia).
- **Validação:** notebook válido; chamadas conferidas no código; 274 testes; guia (14 páginas, sem avisos).
- **Pendentes:** envio só a pedido.

### REV-100 — Pastas obrigatórias e comandos da linha de comandos

- **Data:** 2026-11-30, 18:27 a 18:38 WET.
- **Cor:** Cinzento-azulado `#37474F`, RGB (55, 71, 79). Marcador no `PROGRESS.md`; no guia o texto fica a preto (regra do guia).
- **O quê:** `README.md` com as secções «O que é preciso para correr» (para o pipeline: `codigo/src/`, `codigo/manifests/`, `codigo/modelos/`, `codigo/configs/authorizations/pipeline.json`; para `reproducao.ipynb`: o notebook, `codigo/src/ais/`, os mesmos manifesto e modelos, `reproducao.json` e `documentacao/latex/relatorio/generated/`; para os programas: `pyproject.toml` e `codigo/`) e «Correr pela linha de comandos» (instalação, notebooks com `nbconvert`, testes, programas só com o treino). Tabela das pastas no início de `codigo/src/pipeline.ipynb`. Guia com duas subsecções. `train_windows.py` usa `codigo/modelos/baseline.pt` (o mesmo ficheiro, mesmo SHA-256) quando `results/baseline_frozen/` não existe, só para confirmar o normalizador.
- **Porquê:** pedido do utilizador: o professor deve poder descarregar só as pastas necessárias e correr o projeto também pela linha de comandos.
- **Correspondência no LaTeX:** **atualizado** (guia).
- **Validação:** cada notebook numa pasta só com as pastas indicadas, sem erros (reprodução com 15 551 e 13); comandos numa cópia do repositório, com os treinos a 1 época; 274 testes; guia sem avisos.
- **Pendentes:** envio só a pedido; o treino completo pelos programas não foi repetido.

### REV-101 — Galeria, guia e estudo dos agentes como anexos do relatório

- **Data:** 2026-11-30, 21:44 a 22:10 WET.
- **Cor:** Vermelho-escuro `#B71C1C`, RGB (183, 28, 28). Marcador no `PROGRESS.md`; no LaTeX o texto fica a preto, por decisão do utilizador (aprovou o plano com «texto a preto»).
- **O quê:** a galeria de viagens passa a estar completa no Anexo B e o guia de desenvolvimento e a comparação dos fluxos com agentes entram como Anexos C e D. Os três passam ao modelo IJCAI--ECAI 26 do relatório; o texto de cada um fica num só ficheiro (`viagens/galeria_corpo.tex`, gerado por `build_trip_gallery_pdf`; `documentacao/latex/guia_desenvolvimento/guia_corpo.tex`; `documentacao/latex/investigacao_agentes/investigacao_corpo.tex`), lido pelo PDF separado e pelo relatório. Ficheiros: `relatorio_pt.tex` (preâmbulo e anexos), `guia_desenvolvimento.tex`, `comparacao_workflows.tex`, os três `*_corpo.tex`, `build_trip_gallery_pdf.py` e o seu teste, os PDF (`relatorio_IAHC_DINIS_ROSA.pdf`, `guia_desenvolvimento.pdf`, `comparacao_workflows.pdf`, `galeria_viagens.pdf`), `README.md`, `AGENTS.md` §8, `investigacao_agentes/README.md` e os registos.
- **Porquê:** recomendação do professor: os documentos são necessários para o projeto e devem ir com o relatório.
- **Como:** sem mudar frases (só a apresentação de cada anexo, a frase do Anexo B, a referência à árvore como Figura, as descrições do guia sobre a nova estrutura e uma frase nas declarações de IA). O limite de 15 páginas conta até às referências (decisão do utilizador). Etiqueta local `antes-anexos-b-c-d`.
- **Correspondência no LaTeX:** **atualizado** (relatório, guia, estudo e galeria), a preto.
- **Validação:** relatório com 40 páginas, sem `??` nem referências repetidas, páginas 1 a 9 iguais píxel a píxel às anteriores; guia (9 páginas) e estudo (10) sem avisos; galeria (13 páginas); comparação palavra a palavra com os PDF anteriores sem perdas de conteúdo; 276 testes.
- **Pendentes:** leitura do utilizador; envio só a pedido.

### REV-102 — Guia fora do relatório; comparação no Anexo B e galeria no fim

- **Data:** 2026-11-30, 22:12 a 22:20 WET.
- **Cor:** Azul-índigo-escuro `#1A237E`, RGB (26, 35, 126). Marcador no `PROGRESS.md` e em `processo/00`; no LaTeX o texto fica a preto, como na REV-101.
- **O quê:** o guia de desenvolvimento deixa de ser anexo do relatório; a comparação dos fluxos com agentes passa de Anexo D a Anexo B; a galeria passa de Anexo B a Anexo C, o último. O texto do guia volta a `guia_desenvolvimento.tex` (sai `guia_corpo.tex`). Ficheiros: `relatorio_pt.tex`, `guia_desenvolvimento.tex`, `investigacao_corpo.tex`, `comparacao_workflows.tex`, `investigacao_agentes/README.md`, `build_trip_gallery_pdf.py` e `galeria_viagens/README.md`, a galeria regenerada, os PDF, `README.md`, `AGENTS.md` §8, `processo/00` e os registos.
- **Porquê:** pedido do utilizador: o guia é uma espécie de `README.md` e fica mal no relatório; a galeria, por ser só imagens, deve ir para o fim.
- **Correspondência no LaTeX:** **atualizado** (relatório, guia, estudo e galeria), a preto.
- **Validação:** relatório com 32 páginas, sem `??`, páginas 1 a 9 iguais às de antes da REV-101 salvo «Anexo C» nas referências à galeria (páginas 3 e 5); guia e estudo sem avisos; 276 testes.
- **Pendentes:** leitura do utilizador; envio só a pedido.

### REV-103 — Galeria com cada viagem numa coluna

- **Data:** 2026-11-30, 22:22 a 22:35 WET.
- **Cor:** Verde-petróleo-escuro `#004D40`, RGB (0, 77, 64). Marcador no `PROGRESS.md`; no LaTeX a galeria é gerada e fica a preto.
- **O quê:** `build_trip_gallery_pdf` deixa de pôr as viagens numa só coluna da página: cada viagem (título, imagem à largura da coluna e tabela com `tabularx`) ocupa uma coluna do texto. Ficheiros: `build_trip_gallery_pdf.py`, `test_trip_gallery_pdf.py`, a galeria regenerada (`viagens/galeria_corpo.tex`, `galeria_viagens.tex` e `.pdf`), `relatorio_pt.tex` (comentário), o guia e os PDF.
- **Porquê:** pedido do utilizador, aceite depois de ver o resultado.
- **Correspondência no LaTeX:** **atualizado** (galeria e relatório, a preto).
- **Validação:** galeria com 6 páginas; relatório com 25, sem `??` nem linhas largas, revisto em imagem; 276 testes.
- **Pendentes:** leitura do utilizador; envio só a pedido.

### REV-104 — Acabamento do relatório: português, repositório e declaração de uso de agentes de IA

- **Data:** 2026-11-30, 22:55 a 23:10 WET.
- **Cor:** Azul-vivo `#0057D9`, RGB (0, 87, 217). Marcador no `PROGRESS.md`; no LaTeX, `\revtext{rev104}{…}` em todo o texto novo ou substituído, a pedido do utilizador («fazer uma cor nova, para ver onde alteraste»). A galeria é gerada e fica a preto.
- **O quê** (pontos 1.2 a 1.7 da revisão pedida pelo utilizador; o 1.1, retirar os números de linha, não se faz: ficam, como nas instruções do modelo):
  - «Abstract» e «References» passam a «Resumo» e «Referências» (relatório, guia e estudo; ambiente `abstract` e `\refname` redefinidos no preâmbulo, sem tocar no `ijcai26.sty`).
  - Afiliação em português, «Universidade de Coimbra, Departamento de Engenharia Informática», no relatório, no guia, no estudo e no gerador da galeria (`build_trip_gallery_pdf.py`; galeria regenerada).
  - Secção 5.7: o repositório público (URL), o `README.md`, `reproducao.ipynb`, `codigo/src/pipeline.ipynb`, o guia e os PDF separados dos Anexos B e C.
  - Secção nova, sem número, antes das referências: «Declaração de uso de agentes de IA» (Claude Code com Haiku, Sonnet e Opus; Abacus.AI para a segunda implementação do filtro, sem dados; ferramentas das tentativas anteriores; o que decidiu o autor; regras do `AGENTS.md`; remissão para o Anexo B). Factos tirados do estudo do Anexo B.
  - Secção 4.4: «σ = M/6 ≈ 50,2» sem o espaço depois da vírgula (`\ptnum`).
  - Secção 3.1: o conjunto de dados passa a citar-se como publicado no Zenodo e espelhado no Kaggle, coerente com a referência e com o código, que descarrega do Zenodo.
  - Guia: o relatório tem 26 páginas (as referências acabam na página 10).
- **Porquê:** pedido do utilizador depois da revisão do projeto antes da entrega.
- **Correspondência no LaTeX:** **atualizado** (`relatorio_pt.tex`, `guia_desenvolvimento.tex`, `comparacao_workflows.tex`, a cor; galeria a preto).
- **Validação:** relatório (`watch_latex.sh --once`) com 26 páginas, sem `??`, revisto em imagem (páginas 1, 5, 9 e 10); guia 9 páginas e estudo 10, sem erros (os 21 avisos de *hyperref* do guia já existiam); galeria 6 páginas; 276 testes.
- **Correção da mesma revisão (23:12 a 23:16 WET), a pedido do utilizador:** o repositório é **privado** (pedido do docente), não público: Secção 5.7 («repositório privado do projeto, no GitHub») e Anexo B («cada uma num repositório próprio no GitHub», antes «público»). A declaração passa à **primeira pessoa** («Fiz», «Defini», «Revi»), em vez de «o autor». O corpo do relatório mantém a forma impessoal («usa-se», «testou-se»). Relatório 26 páginas sem `??`, revisto em imagem (p. 9); estudo 10 páginas sem erros.
- **Segunda correção da mesma revisão (23:20 a 23:25 WET), a pedido do utilizador:** primeira pessoa nos documentos de entrega. `README.md` e `codigo/src/ais/README.md`: «máquina do autor» passa a «no meu computador» ou «localmente, no meu computador». Guia (a azul): «máquina do autor» → «no meu computador»; «decisão/autorização do utilizador» → «minha»; «preferências do utilizador» → «as minhas preferências»; declaração «a meu pedido e sob a minha orientação». Guia 9 páginas sem erros. Ficam na terceira pessoa, de propósito: os registos dos agentes (`AGENTS.md`, `processo/`), os modelos do kit e, por decidir, o Anexo B (estudo dos fluxos com agentes).
- **Terceira correção da mesma revisão (23:20 a 23:25 WET), decisão do utilizador sobre o Anexo B:** o estudo fica na terceira pessoa, porque foi escrito inteiramente pelo agente, sob a orientação do utilizador, sem texto dele; isto fica explícito numa «Nota sobre a autoria» depois do resumo do estudo, numa frase na sua declaração de uso de IA e na declaração do relatório («o Anexo B é a exceção»). Os restantes documentos (relatório, guia, README) têm parte da escrita do utilizador e por isso estão na primeira pessoa. Relatório 26 páginas sem `??`, página 11 revista em imagem; estudo 10 páginas sem erros.
- **Pendentes:** envio a pedido; as referências passam para a página 10 e os anexos começam na 11 (a página 10 fica com uma coluna de referências); envio só a pedido.
- **Quinta correção (23:42 a 23:46 WET), a pedido do utilizador:** a «Nota sobre a autoria» do início do Anexo B repetia a declaração de uso de IA do fim; sai a nota e a declaração fica com o que só a nota dizia («o utilizador» e «o autor» designam Dinis Rosa; frases dele entre aspas; os outros documentos têm parte da sua escrita e estão na primeira pessoa). Como no Anexo D, a declaração fica só no fim. Relatório 34 páginas sem `??`, declaração revista em imagem (p. 18); estudo 10 páginas sem erros.
- **Sexta correção (23:50 a 23:53 WET), a pedido do utilizador:** na declaração do relatório, a primeira frase passa a «Este trabalho foi realizado com a ajuda de agentes de programação de IA»; sai a frase sobre a Abacus.AI (segunda implementação do filtro, parte secundária) e a última frase lista os outros agentes usados nas várias tentativas: GitHub Copilot, Cline, Antigravity (Gemini), Abacus.AI e opencode (este acrescentado pelo agente, por constar do Anexo B). Relatório 34 páginas sem `??`, página 9 revista em imagem.
- **Sétima correção (23:54 a 23:57 WET), a pedido do utilizador:** no Anexo B (e no PDF separado do estudo) a declaração de uso de IA passa do fim para logo a seguir ao resumo, para quem lê saber desde o início que o estudo foi gerado por IA. Texto igual, só muda de sítio. Relatório 34 páginas sem `??`; início do Anexo B (p. 11) e primeira página do estudo revistos em imagem.
- **Oitava correção (23:58 a 00:00 WET), a pedido do utilizador:** o *abstract* em inglês do estudo dos agentes deixa de aparecer no Anexo B (fica só o resumo em português) e continua no PDF separado. Macro `\abstractIngles` em `investigacao_corpo.tex`: `comparacao_workflows.tex` mostra-a e `relatorio_pt.tex` não. Relatório 34 páginas sem `??`, sem o *abstract* (confirmado com `pdftotext`), p. 11 revista em imagem; estudo 10 páginas com o *abstract*.

### REV-105 — O guia de desenvolvimento volta ao relatório como Anexo D

- **Data:** 2026-11-30, 23:27 a 23:36 WET.
- **Cor:** Laranja-vivo `#E8590C`, RGB (232, 89, 12). Marcador no `PROGRESS.md` e em `processo/00`; no LaTeX, `\revtext{rev105}{…}` no texto novo (título e introdução do Anexo D, «(Anexo~D)» na Secção 5.7, frases do guia sobre o seu papel e as páginas). O texto do guia que só mudou de ficheiro mantém as cores que tinha.
- **O quê:** pedido do utilizador: o guia entra no relatório como último anexo (D), depois da galeria. O texto do guia passa para `documentacao/latex/guia_desenvolvimento/guia_corpo.tex`, lido por `guia_desenvolvimento.tex` (PDF separado) e pelo relatório (num grupo, com `\anexoDesceNivel`). A galeria (Anexo C) passa a ficar num grupo, para o Anexo D voltar ao nível de secção. Atualizados `README.md`, `AGENTS.md` §8, `processo/00`, o `README.md` da galeria e o guia (é o Anexo D; 34 páginas com os anexos).
- **Porquê:** o relatório remete para o guia; o utilizador achou que vale a pena tê-lo nos anexos (substitui a REV-102 nesse ponto).
- **Correspondência no LaTeX:** **atualizado** (`relatorio_pt.tex`, `guia_desenvolvimento.tex`, `guia_corpo.tex`).
- **Validação:** relatório (`watch_latex.sh --once`) com 34 páginas, sem `??`; Anexo D nas páginas 26 a 34, revisto em imagem; páginas 1 a 10 com o mesmo texto, salvo «(Anexo D)» na 5; guia 9 páginas sem erros; 276 testes.
- **Pendentes:** leitura do utilizador; envio só a pedido.

### REV-106 — Página 10 cheia, sigla IACH, README sem REV e nota nos registos

- **Data:** 2026-12-01, 00:05 a 00:15 WET.
- **Cor:** Roxo-vivo `#9C36B5`, RGB (156, 54, 181). Marcador nos registos; no LaTeX, `\revtext{rev106}{…}` nos nomes de ficheiro mudados e no número de páginas do guia (a mudança da página 10 é só de disposição, sem texto).
- **O quê** (pedido do utilizador, pontos da revisão antes da entrega):
  - Os anexos começam logo a seguir às referências (sai o `\clearpage`): a página 10 fica cheia e o relatório passa de 34 para 33 páginas (A e B na 10, C na 20, D na 25).
  - A sigla da cadeira é **IACH** (Inteligência Artificial Centrada no Humano): `relatorio_IAHC_DINIS_ROSA.pdf` → `relatorio_IACH_DINIS_ROSA.pdf` e `proposta_IAHC_DINIS_ROSA.pdf` → `proposta_IACH_DINIS_ROSA.pdf` (conteúdo igual, `git mv`); `-jobname` no vigilante local e nos comandos; `README.md`, `AGENTS.md`, guia e ligações dos dois notebooks.
  - `README.md`, `codigo/src/ais/README.md` e `codigo/tests/README.md` sem referências `REV-`.
  - `PROGRESS.md`, `REVISION_LOG.md` e `handoff.md` com uma nota no topo: registo interno dos agentes, não é preciso para avaliar nem para correr.
  - Envio da etiqueta `antes-reorganizacao-pastas`, citada no `README.md` (pedido do utilizador).
- **Decisões do utilizador:** o 2.1 (enunciado) e o 2.3 (acesso do professor ao GitHub) ficam por conta dele e consideram-se feitos; o 3.2 (LICENSE) fica por fazer; as cores mantêm-se por agora e cada alteração nova leva uma cor nova.
- **Correspondência no LaTeX:** **atualizado** (`relatorio_pt.tex`, `guia_corpo.tex`, `guia_desenvolvimento.tex`).
- **Validação:** relatório (`watch_latex.sh --once`) com 33 páginas, sem `??`, página 10 revista em imagem; guia 9 páginas sem erros; ligações locais do `README.md` existem; notebooks com JSON válido; 276 testes.
- **Pendentes:** 1.8 (Figuras 3 e 8, legenda da Tabela 4), 1.9 (metadados do PDF), 3.2 (LICENSE), 4.1 (instalação do zero), 4.2 (aviso Windows/macOS), cores para preto antes da entrega.

### REV-107 — Figura 8 com os nomes do relatório, legenda da Tabela 4 e metadados dos PDF

- **Data:** 2026-12-01, 00:16 a 00:30 WET.
- **Cor:** Verde-esmeralda `#0CA678`, RGB (12, 166, 120). Marcador nos registos; no LaTeX, `\revtext{rev107}{…}` no texto novo da legenda da Tabela 4 (os metadados não são texto visível; a Figura 8 é uma imagem gerada).
- **O quê** (pedido do utilizador, pontos 1.8b, 1.8c e 1.9):
  - **Figura 8:** «antes» e «depois» passam a «baseline» e «baseline + pós-processamento», no gráfico de cima (legendas, agora por baixo dos gráficos para não taparem barras) e na linha temporal. `build_postproc_results`: nomes em `BEFORE`/`AFTER` e opção nova `--trip-figure-only`, que refaz só a linha temporal a partir das previsões guardadas da validação, com a autorização nova `codigo/configs/authorizations/validation_report_figure_postproc.json` (citação literal do utilizador) e uma entrada `report_figures` no `results/access_log.jsonl` (2026-12-01 00:21 UTC). Sem medir, filtrar nem escolher nada. Teste sintético novo (`test_postproc_figure_authorization.py`).
  - **Tabela 4:** a legenda explica que o teste é otimista «porque este conjunto serviu para escolher a época e o limiar».
  - **Metadados** (`\hypersetup`: título, autor, assunto, palavras-chave, língua `pt-PT`) no relatório, no guia e no estudo. Feito por um subagente (Sonnet), revisto pelo coordenador (diff e `pdfinfo`).
- **Correspondência no LaTeX:** **atualizado** (`relatorio_pt.tex`, `guia_desenvolvimento.tex`, `comparacao_workflows.tex`; figuras `posproc_resultados.png` e `posproc_viagem.png`).
- **Validação:** relatório (`watch_latex.sh --once`) com 33 páginas, sem `??`, páginas 7 e 8 revistas em imagem; `pdfinfo` com título, autor, assunto e palavras-chave nos três PDF; guia 9 e estudo 10 páginas sem erros; 278 testes.
- **Pendentes:** 1.8a (só explicado: a Figura 3 e os eixos de algumas figuras usam ponto decimal), 3.2 (LICENSE), 4.1, 4.2, cores para preto.

### REV-108 — Vírgula decimal nas figuras e aviso de que só se testou em Linux

- **Data:** 2026-12-01, 00:28 a 00:35 WET.
- **Cor:** Ciano `#1098AD`, RGB (16, 152, 173). Marcador nos registos. Sem texto novo no LaTeX (mudam imagens geradas e o `README.md`).
- **O quê** (pedido do utilizador, pontos 1.8a e 4.2):
  - **Vírgula decimal, regra do português:** `build_final_results.save` passa a pôr vírgula nos eixos numéricos de todas as figuras do relatório (`CommaFormatter`, `use_decimal_comma`; eixos com rótulos de texto ficam iguais); as percentagens escritas à mão nas matrizes de confusão (`build_final_results`, `build_window_results`, `build_validation_results`) e nas figuras de diagnóstico, e os rótulos «σ» e «limiar» da Figura 3, usam `pt`. Teste sintético novo (`test_decimal_comma.py`).
  - **Figuras geradas de novo:** Figura 3 (`plot_postprocessing_kernel`, dados sintéticos) e parte de cima da Figura 8 (`build_postproc_results --results-figure-only`, só resumos). **Ficam por gerar** a Figura 6 (eixo da perda) e a parte de cima da Figura 7 (percentagens da matriz de confusão): os seus programas leem dados do `test` e do `validation` e precisam de uma autorização explícita do utilizador, ainda não dada.
  - **`README.md`:** o projeto foi desenvolvido e testado só em Linux; não foi testado em Windows nem em macOS.
- **Decisão do utilizador:** as cores e os pontos 2.1 e 2.3 (enunciado e acesso do professor) dão-se como resolvidos e saem da lista.
- **Correspondência no LaTeX:** **atualizado** (figuras `posproc_janela.png` e `posproc_resultados.png`; o `.tex` não muda).
- **Validação:** relatório (`watch_latex.sh --once`) com 33 páginas, sem `??`, página 4 revista em imagem e as duas figuras vistas; 280 testes.
- **Pendentes:** Figuras 6 e 7 (autorização), 3.2 (LICENSE), 4.1 (instalação do zero).

### REV-109 — Figuras 6 e 7 com vírgula decimal

- **Data:** 2026-12-01, 00:36 a 00:41 WET.
- **Cor:** Verde-relva `#5C940D`, RGB (92, 148, 13). Marcador nos registos. Sem texto novo no LaTeX (mudam imagens geradas).
- **O quê** (fim do ponto 1.8a, com autorização explícita do utilizador: «Ok, deves corrigir 1.8a. Sim, deves fazer a parte de correr o código e assim, para gerar as imagens novas.»):
  - Autorizações novas: `test_report_figures_comma.json` (só `test`) e `validation_report_figure_comma.json` (só `validation`), com a citação literal; nenhuma medição nem escolha.
  - `build_window_results --report-figures-only` passa a usar a autorização nova (a da REV-072 fica no repositório como registo) e voltou a gerar as Figuras 4, 5 e 6 a partir dos resultados guardados do `test`: só a 6 mudou (eixo da perda com vírgula); a 4 e a 5 saíram iguais byte a byte.
  - `build_validation_results`: opção nova `--summary-figure-only`, que refaz só a parte de cima da Figura 7 a partir do resumo `final_validation.json` (sem ler previsões); percentagens da matriz de confusão com vírgula. Teste sintético novo (recusa uma autorização inválida antes de ler).
  - Duas entradas `report_figures` no `results/access_log.jsonl` (2026-12-01 00:38 UTC: `test` e `validation`).
- **Correspondência no LaTeX:** **atualizado** (figuras `janelas_perda.png` e `validacao_resumo.png`; o `.tex` não muda).
- **Validação:** relatório (`watch_latex.sh --once`) com 33 páginas, sem `??`, página 7 revista em imagem; 281 testes.
- **Pendentes:** 3.2 (LICENSE), 4.1 (instalação do zero).

### REV-110 — Instalação do zero testada; número de testes atualizado

- **Data:** 2026-12-01, 00:42 a 00:58 WET.
- **Cor:** Rosa-framboesa `#D6336C`, RGB (214, 51, 108). Marcador nos registos; no LaTeX, `\revtext{rev110}{…}` no número de testes do guia (Anexo D).
- **O quê** (ponto 4.1, pedido do utilizador): instalação do zero numa pasta temporária, como o professor faria: `git clone` do GitHub (commit `f3277ab`), `python3 -m venv`, `pip install -r requirements.txt` e `pip install -e . --no-deps` (Python 3.14.4, Linux; cerca de 2 min, 1,6 GB), `pytest` sem dados (280 passaram, 1 saltado), `pipeline.ipynb` com `nbconvert` (descarregou o CSV do Zenodo, MD5 confirmado; sem erros; 3 min), `reproducao.ipynb` («RESULTADOS REPRODUZIDOS: 15551 valores iguais aos originais e os 13 números do relatório coincidem»; 45 s), os programas da linha de comandos do README sem treino (`verify_trip_count`, `count_shared_vessels`, `build_clean_dataset --split train`, `check_units_train`, `count_anomalies_train`: todos sem erros), o exemplo em Python do README (correu) e `pytest` com dados (281 passaram).
- **Problema encontrado e corrigido:** o `README.md` dizia «Esperado: `276 passed`» e o guia «276 casos»; há agora 281 testes. Corrigidos para 281 (e `280 passed, 1 skipped` antes de haver dados).
- **Não testado:** os três treinos de 300 épocas (cerca de 50 min), Windows e macOS, abrir os notebooks no JupyterLab ou no VS Code (só com `nbconvert`).
- **Correspondência no LaTeX:** **atualizado** (`guia_corpo.tex`; relatório e guia compilados).
- **Validação:** relatório 33 páginas sem `??`; guia 9 páginas sem erros. A correção está só em commits locais (o utilizador não pediu push nesta tarefa), por isso o novo teste no clone usou a cópia de trabalho do README.
- **Pendentes:** 3.2 (LICENSE); push a pedido.

### REV-111 — Versão final: todo o texto a preto

- **Data:** 2026-12-01, 00:56 a 01:03 WET.
- **Cor:** Preto `#000000`, RGB (0, 0, 0) (a revisão tira as cores; não acrescenta texto).
- **O quê:** a pedido do utilizador, para enviar ao professor, todo o texto passa a preto no relatório, no guia e no estudo dos agentes. A macro `\revtext` passa a `\newcommand{\revtext}[2]{#2}` nos três preâmbulos (`relatorio_pt.tex`, `guia_desenvolvimento.tex`, `comparacao_workflows.tex`); as marcas `\revtext{revNNN}{…}` ficam no código-fonte como registo, e um comentário diz como voltar a ver as cores. A galeria já estava a preto. A moldura clara das listagens do Anexo B e as cores das figuras não são texto e mantêm-se.
- **Correspondência no LaTeX:** **atualizado** (os três documentos compilados; cópia de entrega atualizada).
- **Validação:** relatório 33 páginas sem `??`; guia 9 e estudo 10 páginas sem erros; `mutool draw -F stext`: nenhum carácter nas cores das revisões (antes, 3 618 no relatório); só restam os tons dos números dentro dos gráficos do Anexo B.
- **Pendentes:** 3.2 (LICENSE); envio a pedido.

### REV-112 — LICENSE: MIT para o código, CC BY 4.0 para o resto

- **Data:** 2026-12-01, 20:12 a 20:21 WET.
- **Cor:** Índigo-vivo `#364FC7`, RGB (54, 79, 199). Marcador nos registos; no LaTeX, `\revtext{rev112}{…}` na entrada `LICENSE` do guia (Anexo D), com `\definecolor{rev112}` no relatório e no guia. Como `\revtext` não pinta desde a REV-111, o texto aparece a preto. A árvore da raiz (listagem) não admite cor: o `LICENSE` entra nela sem marca.
- **O quê** (ponto 3.2, pedido do utilizador; licenças escolhidas por ele): `LICENSE` novo na raiz, com MIT (texto legal em inglês) para `codigo/src/`, `codigo/tests/`, `codigo/configs/`, `reproducao.ipynb`, `documentacao/latex/investigacao_agentes/scripts/`, `pyproject.toml`, `requirements.txt` e `.gitignore`; CC BY 4.0 para o resto (documentos, relatório, figuras, galeria, `codigo/modelos/`, manifesto); exceção do modelo IJCAI-ECAI 2026 (`ijcai26.sty`, `named.bst`); atribuição do dataset (Song Wu, Zenodo, DOI 10.5281/zenodo.7283281, CC BY 4.0). `README.md`: linha na tabela «Estrutura» e secção «Licença». Guia: `LICENSE` na árvore e na lista de ficheiros da raiz.
- **Onde:** branch local `fork` (worktree `../projeto de IA_ AIS-fork`), commit `d63943e`; o `main` não mudou.
- **Correspondência no LaTeX:** **atualizado** (`guia_corpo.tex`, preâmbulos de `guia_desenvolvimento.tex` e `relatorio_pt.tex`; os dois PDF compilados; cópia de entrega atualizada).
- **Validação:** guia 9 páginas sem erros; relatório 33 páginas sem `??`, páginas 1 a 24 com o texto igual ao da entrega anterior, página 28 revista em imagem. Testes não corridos de novo depois da alteração (só documentação; 281 passaram no fork antes dela).
- **Pendentes:** juntar ao `main` e enviar, só a pedido.
- **Nota:** o texto das licenças (MIT e CC BY 4.0) foi substituído pela REV-115 (todos os direitos reservados); ficou nunca enviado nem publicado.

### REV-113 — Material para a defesa: apresentação, notas do orador e explicação do código

- **Data:** 2026-12-06, 19:50 a 20:40 WET.
- **Cor:** Ocre-escuro `#9C6500`, RGB (156, 101, 0). Marcador nos registos. Os documentos são novos e estão todo a preto, como a versão final (REV-111); não há `\revtext` neles.
- **O quê** (pedido do utilizador para a defesa de 2026-12-07): nova pasta `documentacao/latex/apresentacao_final/` com `apresentacao.tex` (Beamer 16:9, 13 diapositivos principais e 13 de reserva), `notas_orador.tex`, `explicacao_codigo.tex` com `preambulo_codigo.tex`, `partes/codigo_parte1.tex`, `partes/codigo_parte2.tex` e `partes/perguntas.tex`, e os três PDF compilados. Números só por macros geradas (`relatorio/generated/`, `investigacao_agentes/gerado/metricas.tex`).
- **Onde:** branch local `fork`; o `main` não mudou. O relatório, o guia, o estudo e a galeria não mudaram.
- **Correspondência no LaTeX:** não aplicável ao relatório (documentos novos e separados).
- **Validação:** compilação sem erros nem macros indefinidas; revisão em imagem; afirmações dos subagentes conferidas por amostragem no código e no relatório.
- **Pendentes:** leitura do utilizador; juntar ao `main` e enviar, só a pedido.

### REV-114 — Docstrings em todas as funções e classes do código

- **Data:** 2026-12-06, commits às 23:02 WET (hora do `git log`); enviada às 23:07 WET.
- **Cor:** Azul-aço `#1C5D99`, RGB (28, 93, 153). Marcador nos registos; sem texto no LaTeX.
- **O quê** (pedido do utilizador): docstrings em português nas 129 funções e classes de `codigo/src/ais/` que não as tinham; completadas as 12 com menos de 60 caracteres. Docstrings dos módulos e as restantes 154 sem alteração. Frase no `codigo/src/ais/README.md`.
- **Onde:** branch `main` (as REV-112 e REV-113 estão no branch local `fork`, que recebe esta revisão por merge).
- **Correspondência no LaTeX:** não aplicável (o relatório e o guia não mudam).
- **Validação:** AST de cada ficheiro igual à do `HEAD` sem docstrings (54 ficheiros); 281 testes; importação dos 53 módulos e `--help` dos 10 programas; amostra lida contra o código.
- **Envio:** a pedido do utilizador, 2026-12-06 23:07 WET; `origin/main` em `23c19c6`, confirmado com `git ls-remote`.
- **Pendentes:** nenhum.

### REV-115 — LICENSE: todos os direitos reservados (substitui MIT e CC BY da REV-112)

- **Data:** 2026-12-18, 22:25 a 22:35 WET.
- **Cor:** Verde-petróleo `#0B7285`, RGB (11, 114, 133). Marcador nos registos; no LaTeX, `\revtext{rev115}{…}` na entrada `LICENSE` do guia (Anexo D), com `\definecolor{rev115}` no relatório e no guia. Como `\revtext` não pinta desde a REV-111, o texto aparece a preto (o utilizador não pediu cor nova; mantido). A cor é parecida com o ciano `#1098AD` da REV-108, embora mais escura.
- **O quê** (decisão do utilizador, opção A, depois de ver as alternativas: o projeto pode vir a ser tese de mestrado e a ter parceria com uma empresa, e não quer que o usem sem o saber nem sem pedir autorização): `LICENSE` reescrito como «todos os direitos reservados» (Copyright (c) 2026 Dinis Rosa), com o repositório visível para consulta e avaliação, sem licença de uso, cópia, modificação, distribuição nem venda sem autorização escrita; contacto pelo perfil do GitHub `DinisRosa` (não pelo email); versão curta em inglês; exceção do modelo IJCAI-ECAI 2026; nota sobre as bibliotecas de terceiros; os dados do Zenodo (Song Wu, CC BY 4.0) mantêm a sua licença e a atribuição. `README.md`: linha da tabela «Estrutura» e secção «Licença». Guia (Anexo D): entrada `LICENSE`.
- **Verificação das dependências** (leitura dos metadados dos 113 pacotes do `iach-ais-venv-4`): nenhuma impõe abrir o código; só `certifi` e `fqdn` (por arrasto do `jupyterlab`) têm MPL-2.0, de copyleft fraco, que só afetaria ficheiros seus que fossem modificados e distribuídos. Não é aconselhamento jurídico.
- **Onde:** branch local `fork`; o `main` não mudou.
- **Correspondência no LaTeX:** **atualizado** (`guia_corpo.tex`, preâmbulos de `guia_desenvolvimento.tex` e `relatorio_pt.tex`; guia e relatório compilados; cópia de entrega do relatório atualizada).
- **Validação:** guia 9 páginas sem erros; relatório 33 páginas sem `??`; comparação do texto do PDF com a cópia de entrega anterior: só mudou a entrada `LICENSE` do Anexo D (o resto, só espaços). Testes não corridos (só documentação; nenhum código mudou).
- **Pendentes:** confirmar as regras da universidade sobre a propriedade intelectual do trabalho; decidir se se junta ao `main` e se o repositório passa a público (só a pedido do utilizador); acrescentar um email de contacto, se o utilizador quiser.

### REV-116 — Etiqueta `entrega-ao-professor`: o que vem depois é pós-entrega

- **Data:** 2026-12-18, 22:41 a 22:58 WET.
- **Cor:** Terracota `#C2410C`, RGB (194, 65, 12). Marcador nos registos; sem texto no LaTeX.
- **O quê** (pedido do utilizador): etiqueta anotada `entrega-ao-professor` no `23c19c6` (2026-12-06 23:02 UTC), para marcar a versão que o professor tem para avaliação; o trabalho a partir daqui é pós-entrega. Escolha do commit: pela API do GitHub, o repositório tem um só fork (criado a 2026-12-09 13:43 UTC, na conta `luismacmacedo`, que se assume ser a do professor) e o `main` desse fork está no `23c19c6`, igual ao `origin/main`. A primeira versão da etiqueta (no `a379660`, local, só com o registo do envio) foi apagada e recriada. Linha nova na tabela de etiquetas do `README.md`.
- **Onde:** a etiqueta foi enviada ao GitHub a pedido do utilizador (2026-12-18, só a etiqueta: `git push origin refs/tags/entrega-ao-professor`; o `origin/main` ficou em `23c19c6`). O registo está no branch local `fork`. Os commits do `fork` depois dela são a REV-112 (LICENSE, depois substituída pela REV-115), a REV-113 (material da defesa), os dois merges do `main` e a REV-115.
- **Correspondência no LaTeX:** não aplicável.
- **Validação:** `git rev-list -n1` confirma a etiqueta no `23c19c6`; `git ls-remote` mostra a etiqueta no GitHub e o `main` remoto sem mudar; `gh api` para o repositório (`forks`) e para o `main` do fork. Os commits do `fork` depois da etiqueta incluem o `a379660` (registo do envio), que o professor não viu.
- **Pendentes:** nenhum quanto à etiqueta. Juntar o `fork` ao `main` e enviar branches: só a pedido.

### REV-117 — Junção do `fork` ao `main` (local)

- **Data:** 2026-12-18, 22:57 a 23:02 WET.
- **Cor:** Violeta `#5F3DC4`, RGB (95, 61, 196). Marcador nos registos; sem texto no LaTeX.
- **O quê** (pedido do utilizador): `git merge --ff-only fork` no `main` local. O `main` (`a379660`) era antepassado do `fork`, por isso o avanço foi simples, sem merge commit nem conflitos. Passam para o `main` a REV-112 a REV-116: `LICENSE` («todos os direitos reservados», REV-115, que substitui a MIT e a CC BY da REV-112), secção «Licença» do README e entrada no guia, material da defesa (`documentacao/latex/apresentacao_final/`), linha da etiqueta no README e os registos.
- **Onde:** `main` local, worktree `../projeto de IA_ AIS`. Sem push: o `origin/main` continua em `23c19c6` (a versão que o professor tem; etiqueta `entrega-ao-professor`) e o fork do professor não muda.
- **Correspondência no LaTeX:** não aplicável (os PDF já tinham sido compilados na REV-115).
- **Validação:** ver o `handoff.md`. Nenhum código mudou; testes não corridos.
- **Pendentes:** enviar o `main` e tornar o repositório público, só a pedido; regras da universidade sobre propriedade intelectual.

### REV-118 — Envio do `main` e repositório público

- **Data:** 2026-12-18, 23:00 a 23:08 WET.
- **Cor:** Bege-tostado `#B08968`, RGB (176, 137, 104). Marcador nos registos; sem texto no LaTeX.
- **O quê** (pedido do utilizador): `git push origin main` (`23c19c6..75a44b4`, 11 commits). O utilizador tornou o repositório público e decidiu mantê-lo. O fork do professor (criado a 2026-12-09 13:43 UTC) separou-se do repositório (documentação do GitHub: forks privados de um repositório que passa a público ficam privados e independentes); a API passou a dar `forks_count` 0. A ligação não se restabelece ao voltar a privado.
- **Onde:** GitHub (`main` e etiqueta `entrega-ao-professor`); registos no `fork` e no `main` locais.
- **Correspondência no LaTeX:** **não atualizada, de propósito.** O relatório entregue (secção 5.7, `relatorio_pt.tex`) diz «repositório privado»; é o texto que o professor avaliou.
- **Validação:** API do GitHub: `main` em `75a44b4`, etiqueta em `34629d3` (→ `23c19c6`), `visibility: public`. Fork separado não confirmado diretamente (privado, de outra conta). Nenhum código mudou; testes não corridos.
- **Pendentes:** regras da universidade sobre propriedade intelectual; a causa do «Repository is disabled» por SSH (visto uma vez).

### REV-119 — Worktree do `fork` apagado

- **Data:** 2026-12-18, 23:09 a 23:13 WET.
- **Cor:** Verde-azeitona `#6B8E23`, RGB (107, 142, 35). Marcador nos registos; sem texto no LaTeX.
- **O quê** (pedido do utilizador): apagada a pasta `../projeto de IA_ AIS-fork` (worktree do branch `fork`), por ser igual ao `main`. Verificado antes: árvore limpa, `results/` e bibliografia iguais, restante regenerável. Removido o atalho `data` antes do worktree para não tocar no `data/` do `main` (intacto: 4 ficheiros, 234 MB).
- **Onde:** disco local; registos no `main`. O branch `fork` foi apagado a seguir, a pedido (`git branch -d`).
- **Correspondência no LaTeX:** não aplicável.
- **Validação:** `git worktree list` só com o `main`; `git branch -a` só mostra o `main`; `git ls-remote` mostra o `main` remoto em `97085ed` e a etiqueta `entrega-ao-professor` no mesmo sítio.
- **Pendentes:** nenhum.
