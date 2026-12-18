# Handoff — Projeto AIS

> **Registo interno.** Ponto de situação para um agente de IA (ou uma pessoa) retomar o trabalho noutra sessão; escrito pelos agentes. Não é preciso para avaliar nem para correr o projeto: para isso, ver o `README.md` e o relatório. [REV-106 | cor #9C36B5]

**Atualizado em 2026-12-18 23:12 WET (UTC+00:00)** (REV-119, worktree `fork` apagado; trabalho só no `main`; REV-118, `main` enviado ao GitHub e repositório **público**, decisão do utilizador; o fork do professor ficou separado; REV-117, `fork` juntado ao `main` local por avanço simples, sem push; REV-116, etiqueta `entrega-ao-professor`: o que vem depois é pós-entrega; REV-115, no branch `fork`: `LICENSE` passa a «todos os direitos reservados», no lugar da MIT e da CC BY da REV-112; REV-114, feita no `main`, enviada a pedido (`origin/main` em `23c19c6`) e juntada ao `fork` por merge: docstrings em todas as funções e classes de `codigo/src/ais/`; REV-113, no branch `fork`: material da defesa em `documentacao/latex/apresentacao_final/` (apresentação, notas do orador, explicação do código); REV-112, no branch `fork`: `LICENSE` com MIT para o código e CC BY 4.0 para o resto; REV-111: **versão final, todo o texto a preto** (`\revtext` já não pinta; marcas no código-fonte); REV-110: instalação do zero testada num clone (tudo correu); número de testes 281 no README e no guia; commits locais, push a pedido; REV-109: Figuras 6 e 7 com vírgula decimal, com autorização explícita do utilizador; REV-108: vírgula decimal nas figuras (Figura 3 e topo da 8 refeitas; 6 e 7 à espera de autorização); README diz que só se testou em Linux; REV-107, a verde `#0CA678`: Figura 8 com «baseline» e «baseline + pós-processamento», legenda da Tabela 4, metadados dos PDF; REV-106, a roxo `#9C36B5`: anexos logo a seguir às referências, 33 páginas; sigla IACH nos PDF (`relatorio_IACH_DINIS_ROSA.pdf`, `proposta_IACH_DINIS_ROSA.pdf`); README sem `REV-`; nota «registo interno» nos registos; REV-105, a laranja `#E8590C`: o guia volta ao relatório como **Anexo D**, o último, com o texto em `guia_corpo.tex`; relatório com 34 páginas; REV-104, a azul `#0057D9`: repositório **privado** (pedido do docente; Secção 5.7 e Anexo B); declaração na primeira pessoa; «Resumo» e «Referências», afiliação em português, repositório e notebooks na Secção 5.7, secção «Declaração de uso de agentes de IA», «≈ 50,2», dados do Zenodo; os números de linha ficam; relatório com 26 páginas; REV-103: na galeria, cada viagem ocupa uma coluna (25 páginas no relatório); REV-102: o guia sai do relatório; anexos A janelamento, B comparação dos fluxos com agentes, C galeria no fim; REV-101: a galeria, o guia e a comparação dos fluxos com agentes passam ao modelo IJCAI do relatório e entram nele como Anexos B, C e D, com o texto num só ficheiro; REV-100: pastas obrigatórias para correr e comandos da linha de comandos no `README.md`, no pipeline e no guia; REV-099: o pipeline diz de onde vem cada função (`rp.` da reprodução, `pl.` só do pipeline); REV-098: o pipeline descarrega sozinho o CSV do Zenodo e cria `data/` quando falta; REV-097: pastas juntas em `codigo/` (`src/`, `tests/`, `configs/`, `manifests/`, `modelos/`) e `documentacao/` (`latex/`, `processo/` com `00` e `01`, `bibliografia/` com a lista dos PDF); REV-096: os três LaTeX em `latex/`, um por subpasta; REV-095: `tests/` dividido nas mesmas pastas que `src/ais/`; REV-094: notebook `src/pipeline.ipynb`; REV-091 a REV-093: código em pastas e nome do PDF; antes, REV-088 a REV-090: notebook de reprodução, arrumação para entrega e instruções de uso). Os caminhos entre parênteses são os de cada revisão. As horas são WET, lidas com `date` ou do `git log`. Versões anteriores estão no histórico do git.

## Ponto de situação

- **Fork (2026-12-01 a 2026-12-18):** o trabalho pós-entrega do `fork` foi feito num worktree à parte (branch `fork`, venv próprio). Em 2026-12-18 o `fork` foi juntado ao `main` (REV-117), o worktree `../projeto de IA_ AIS-fork` foi **apagado** (REV-119) e o trabalho continua só no `main`, neste worktree. O branch `fork` foi apagado a seguir (`git branch -d`, já estava todo no `main`). A versão que o professor tem é a da etiqueta `entrega-ao-professor` (`23c19c6`).
- **REV-114** (2026-12-06, commits às 23:02 WET, `main`): docstrings em português nas 129 funções e classes de `codigo/src/ais/` que não as tinham e nas 12 curtas, com três subagentes Sonnet. Verificado: árvore sintática igual à anterior sem as docstrings (o código executável não mudou), 281 testes, imports e `--help`. Enviada a pedido (23:07 WET; `origin/main` em `23c19c6`, confirmado com `git ls-remote`); o commit que regista o envio é só local. Juntada ao `fork` por merge (23:03 WET); o `main` continua sem a REV-112 nem a REV-113.
- **REV-113** (2026-12-06, 20:40 WET, branch `fork`): material para a defesa de 2026-12-07 (10 minutos), em `documentacao/latex/apresentacao_final/`, tudo a preto: `apresentacao.pdf` (Beamer 16:9, 13 diapositivos e 13 de reserva), `notas_orador.pdf` (o que dizer, 9:40) e `explicacao_codigo.pdf` (85 páginas: todas as funções de `codigo/src/ais/`, notebooks, testes, configurações e perguntas prováveis). Números só por macros geradas. Feito com três subagentes (Opus: apresentação; dois Sonnet: as duas partes do código) e revisto na sessão principal. Compilar a partir da pasta com `pdflatex` (duas vezes; a explicação usa `preambulo_codigo.tex` e `partes/`). **Próximo passo:** a leitura do utilizador antes da defesa.
- **REV-119** (2026-12-18, 23:12 WET): a pedido do utilizador, apagado o worktree `../projeto de IA_ AIS-fork` (o `fork` era igual ao `main`, a árvore estava limpa, `results/` e a bibliografia iguais às do `main`; o resto, venv, `.pytest_cache`, `build/` e auxiliares do LaTeX, é regenerável). Removido primeiro o atalho `data` (para não tocar no `data/` do `main`, que ficou com os mesmos 4 ficheiros e 234 MB), depois `git worktree remove --force`. Sessão de volta ao `main`. A pedido, apagado depois o branch `fork` (`git branch -d`, igual ao `main`) e enviado o registo (`origin/main` em `97085ed`). Cor Verde-azeitona `#6B8E23`.
- **REV-118** (2026-12-18, 23:07 WET): a pedido do utilizador, `git push origin main` (`23c19c6..75a44b4`; a etiqueta `entrega-ao-professor` já estava enviada). O utilizador tornou o repositório **público** e decidiu **mantê-lo**. Efeito: o fork do professor (2026-12-09) separou-se do repositório, como o GitHub prevê para forks privados quando o repositório passa a público; não volta a ligar. A versão a avaliar é a da etiqueta (`23c19c6`). O relatório entregue (secção 5.7) ainda diz «repositório privado»; não se altera. `git ls-remote` deu «Repository is disabled» uma vez após o push (API sem problemas; causa desconhecida). Cor Bege-tostado `#B08968`.
- **REV-117** (2026-12-18, 22:59 WET): `git merge --ff-only fork` no `main` local, a pedido: avanço simples, sem conflitos nem merge commit. O `main` tem agora a REV-112 a REV-116 (LICENSE, material da defesa, etiqueta nos registos); nenhum código mudou. **Sem push:** o `origin/main` e o fork do professor ficam como estão. Cor Violeta `#5F3DC4`.
- **REV-116** (2026-12-18, 22:58 WET, branch `fork`): etiqueta anotada `entrega-ao-professor` no `23c19c6` (2026-12-06 23:02 UTC), **enviada ao GitHub a pedido (só a etiqueta; `origin/main` continua em `23c19c6`)**: é a versão que o professor tem (o fork dele, criado a 2026-12-09 13:43 UTC na conta `luismacmacedo`, tem o `main` nesse commit). **Tudo até aí foi para a avaliação do professor; o que vem depois é pós-entrega.** Os commits do `fork` depois dela são a REV-112, a REV-113, os merges, o registo do envio (`a379660`, que o professor não viu) e a REV-115. Cor Terracota `#C2410C`.
- **REV-115** (2026-12-18, 22:35 WET, branch `fork`): decisão do utilizador (opção A): `LICENSE` reescrito como **todos os direitos reservados** (repositório visível para consulta e avaliação; uso só com autorização escrita; contacto pelo perfil do GitHub `DinisRosa`, sem email), porque o projeto pode seguir para tese de mestrado e parceria com empresa. Dados do Zenodo mantêm a CC BY 4.0; modelo IJCAI com as suas condições. README (tabela e secção «Licença») e guia (Anexo D) acertados; guia (9 páginas) e relatório (33 páginas) recompilados, cópia de entrega atualizada. Verificadas as licenças dos 113 pacotes do ambiente: nenhuma obriga a abrir o código (só `certifi` e `fqdn`, MPL-2.0 por arrasto, não afetam). Cor Verde-petróleo `#0B7285`, texto a preto. **Antes de tornar o repositório público ou juntar ao `main`:** confirmar as regras da universidade sobre propriedade intelectual; decidir se se acrescenta um email ao `LICENSE`.
- **REV-112** (20:21 WET, branch `fork`; texto das licenças substituído pela REV-115): ponto 3.2 feito. `LICENSE` na raiz (MIT para o código; CC BY 4.0 para documentos, relatório, figuras, galeria, modelos e manifesto; modelo IJCAI excluído; atribuição do dataset); secção «Licença» no README; `LICENSE` no guia (Anexo D), com `\revtext{rev112}` (Índigo-vivo `#364FC7`, ainda sem pintar). Commit `d63943e`. Não há pontos da revisão por fazer.
- **REV-111** (01:03 WET): **versão final para o professor, todo o texto a preto** no relatório, no guia e no estudo (`\newcommand{\revtext}[2]{#2}`; as marcas ficam no código-fonte; para voltar a ver as cores, trocar pela linha comentada ao lado). Nas próximas alterações, perguntar ao utilizador se quer cor. Falta só 3.2 (LICENSE).
- **REV-110** (00:58 WET): instalação do zero testada numa pasta temporária, depois apagada: clone, venv novo, `pip install`, `pytest` (280+1 saltado sem dados, 281 com dados), os dois notebooks (pipeline sem erros com descarga do Zenodo; reprodução «RESULTADOS REPRODUZIDOS»), programas da linha de comandos sem treino e o exemplo do README. Corrigido o número de testes (276 → 281). Enviada a pedido (00:54 WET, `origin/main` em `37e65dc`). Falta só 3.2 (LICENSE), por decisão do utilizador.
- **REV-109** (00:41 WET): com autorização explícita (ficheiros `*_comma.json`), Figura 6 e topo da Figura 7 refeitos com vírgula decimal; todas as figuras do relatório usam agora vírgula. Por fazer: 3.2 (LICENSE) e 4.1 (instalação do zero).
- **REV-108** (00:35 WET): vírgula decimal no `save` comum das figuras e nos rótulos à mão; refeitas a Figura 3 e o topo da 8. **A Figura 6 (perda) e o topo da 7 (matriz de confusão) ainda têm ponto**: os programas leem `test`/`validation` e precisam de autorização explícita. README: só testado em Linux. Cores e pontos 2.1/2.3 dados como resolvidos pelo utilizador. Por fazer: Figuras 6 e 7, 3.2 (LICENSE), 4.1.
- **REV-107** (2026-12-01, 00:30 WET): Figura 8 com «baseline» e «baseline + pós-processamento» (legendas por baixo dos gráficos; linha temporal refeita com a autorização `validation_report_figure_postproc.json`, uma leitura registada das previsões guardadas da validação); legenda da Tabela 4 explica porque o teste é otimista; metadados (título, autor, assunto, palavras-chave, língua) nos PDF do relatório, do guia e do estudo. Por fazer: 1.8a (Figura 3 e eixos com ponto decimal; só explicado), 3.2 (LICENSE), 4.1, 4.2, cores para preto.
- **REV-106** (2026-12-01, 00:15 WET): página 10 cheia (anexos sem página nova; A e B na 10, C na 20, D na 25; **33 páginas**); a sigla da cadeira é **IACH** e os PDF mudaram de nome (`documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf`, `proposta_IACH_DINIS_ROSA.pdf`); README sem `REV-`; nota no topo dos registos. Por fazer: 1.8, 1.9, 3.2 (LICENSE), 4.1, 4.2 e as cores para preto. O 2.1 e o 2.3 ficam com o utilizador.
- **REV-105** (23:36 WET): o guia de desenvolvimento é o **Anexo D**, o último (p. 26 a 34). O texto está em `documentacao/latex/guia_desenvolvimento/guia_corpo.tex`, lido pelo PDF do guia e pelo relatório; corrigir só aí e compilar os dois. A galeria (Anexo C) está agora num grupo. O relatório tem **34 páginas**. Enviada a pedido (2026-12-01, 00:02 WET, `origin/main` em `b53d35d`).
- **REV-104** (2026-11-30, 23:10 WET): o utilizador pediu uma revisão do projeto inteiro antes da entrega e escolheu os pontos 1.2 a 1.7 do plano; o 1.1 (retirar números de linha) **não** se faz (decisão do utilizador: ficam, como nas instruções do modelo). Texto novo a **azul `#0057D9`** no relatório, no guia e no estudo, para o utilizador ver onde mudou. O relatório tem agora **26 páginas**: as referências acabam na página 10 (só a coluna da esquerda) e os anexos começam na 11. Primeira pessoa nos documentos de entrega (README, `codigo/src/ais/README.md`, guia: «no meu computador», «decisão minha»); o Anexo B fica na **terceira pessoa** por decisão do utilizador (escrito inteiramente pelo agente, sem texto dele), dito só na declaração de uso de IA, logo a seguir ao resumo do estudo (a «Nota sobre a autoria» saiu por repetir a declaração), e na declaração do relatório. O *abstract* em inglês do estudo só aparece no PDF separado (`\abstractIngles`, definida em `comparacao_workflows.tex` e anulada em `relatorio_pt.tex`). Correção a pedido: o repositório é **privado** (não escrever «público»); a declaração está na **primeira pessoa** (o corpo continua impessoal; nunca «o autor» no relatório). O utilizador quer: aprovar → pedir o push → só depois começar os pontos em «Em aberto». Enviada a pedido (23:16 WET, `origin/main` em `00015cd`). **Próximo passo: esperar que o utilizador aceite começar os pontos em «Em aberto».**
- **Anexos** (REV-101, recomendação do professor; ordem da REV-102): o relatório tem 25 páginas: as 9 do trabalho e os anexos A (janelamento, p. 10), B (comparação dos fluxos com agentes, p. 10 a 19) e C (galeria completa, p. 19 a 25, no fim por ser só imagens; cada viagem numa coluna, seis por página, REV-103). O guia de desenvolvimento **não** entra no relatório (REV-102: é uma espécie de README); o seu texto está todo em `guia_desenvolvimento.tex`. A galeria, o guia e o estudo seguem o modelo IJCAI e continuam como PDF separados; o texto do estudo e o da galeria estão num só ficheiro, lido pelo PDF separado e pelo relatório: `documentacao/latex/investigacao_agentes/investigacao_corpo.tex` e `viagens/galeria_corpo.tex` (gerado por `build_trip_gallery_pdf`). O limite de 15 páginas conta até às referências. Etiqueta local `antes-anexos-b-c-d`.
- O trabalho técnico está **feito**: preparação, CNN baseline, janelas (J0, J50), medição final no `validation` e filtro temporal.
- O repositório está **arrumado para entrega** ao professor (REV-089): `README.md` reescrito, ficheiros do trabalho com agentes em `documentacao/processo/`, relatório em `documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf`, ficheiros sem uso retirados (etiqueta `antes-da-entrega`).
- **`codigo/src/pipeline.ipynb`** (REV-094) mostra o projeto a correr, passo a passo (funções em `codigo/src/ais/reproducao/pipeline.py`; autorização `codigo/configs/authorizations/pipeline.json`; `TREINAR = False` por omissão; viagem do gráfico em `VIAGEM`).
- **`reproducao.ipynb`** (REV-088) repete os resultados com os modelos de `codigo/modelos/` e compara-os com os originais: 15 551 valores e 13 números do relatório iguais.
- O `README.md` e o guia (9 páginas no modelo IJCAI) explicam como o projeto funciona, como instalar, testar e usar (REV-090).
- **Para correr** (REV-100): o `README.md` (e o início do pipeline) diz que pastas são obrigatórias para cada notebook (testado numa pasta só com elas) e tem os comandos para correr tudo pela linha de comandos. `train_windows` usa `codigo/modelos/baseline.pt` quando `results/baseline_frozen/` não existe.
- **Funções do pipeline** (REV-099): o notebook explica que as funções `rp.…` são da reprodução (`codigo/src/ais/reproducao/reproduce.py`, também de `reproducao.ipynb`) e as `pl.…` só do pipeline (`pipeline.py`); cada passo diz o que chama.
- **Dados no pipeline** (REV-098): para correr `codigo/src/pipeline.ipynb` basta o repositório e o ambiente; se faltar o CSV, cria `data/` e descarrega-o do Zenodo (MD5 confirmado). Testado num clone limpo.
- **As pastas** (REV-097): na raiz ficam `codigo/` (código, testes, configurações, manifesto e modelos), `documentacao/` (LaTeX, `processo/` e `bibliografia/`), `viagens/`, `reproducao.ipynb` e os ficheiros de configuração; `data/` e `results/` locais. A pasta `docs/` deixou de existir (`00` e `01` estão em `documentacao/processo/`). Os PDF da bibliografia são locais; a lista vai para o git (`documentacao/bibliografia/README.md`). Etiqueta local `antes-reorganizacao-pastas`.
- **Os LaTeX** (REV-096) estão em `documentacao/latex/`, um por subpasta: `relatorio/` (também a proposta, `build/` e o vigilante), `guia_desenvolvimento/`, `investigacao_agentes/`. Etiqueta local `antes-reorganizacao-latex`.
- **Os testes** (REV-095) estão nas mesmas pastas que o código (`codigo/tests/README.md`; etiqueta local `antes-reorganizacao-tests`).
- **O código está numa pasta por parte do trabalho** (REV-091): `divisao_dados`, `limpeza_dados`, `cnn_comum`, `modelo_baseline`, `modelo_janelas` (J0 e J50), `avaliacao`, `medicao_final`, `pos_processamento`, `galeria_viagens`, `reproducao`. Cada uma tem um `README.md`; `codigo/src/ais/README.md` tem a tabela dos nomes antigos (`ais.cli.…`, `ais.phase1.…`), que ainda aparecem nos ficheiros gerados antes. Etiqueta local `antes-reorganizacao-src`.
- As REV-088 a REV-090 e a etiqueta `antes-da-entrega` foram enviadas (pedido de 2026-11-30, 13:47 WET). Os commits da REV-091 e a etiqueta `antes-reorganizacao-src` foram enviados a pedido (2026-11-30, 15:31 WET; `origin/main` em `ac45c3c`, confirmado com `git ls-remote`). Os commits que registam o envio também foram enviados, a pedido. As REV-092 a REV-097 estão no `origin/main`: a REV-097 foi enviada a pedido (2026-11-30, 18:05 WET; `origin/main` em `dd2240e`, confirmado com `git ls-remote`). A etiqueta `antes-reorganizacao-pastas` é só local. O commit que regista esse envio também foi enviado, a pedido (`9f59b47`). A REV-098 e os blocos de comandos do `README.md` (alteração do utilizador) foram enviados a pedido (2026-11-30, 18:17 WET; `origin/main` em `a9a3211`, confirmado com `git ls-remote`). O commit que regista esse envio também foi enviado, a pedido (`0460c03`). As REV-099 e REV-100 estão no `origin/main` (`3096439`). Os commits da REV-101 e a etiqueta `antes-anexos-b-c-d` foram enviados a pedido (2026-11-30, 22:09 WET; `origin/main` em `cf914a0` e a etiqueta em `3096439`, confirmados com `git ls-remote`). O commit que regista esse envio (`14d47ed`) e os da REV-102 foram enviados a pedido (2026-11-30, 22:20 WET; `origin/main` em `265d43a`, confirmado com `git ls-remote`). O commit que regista esse envio (`8507d64`) e os da REV-103 foram enviados a pedido (2026-11-30, 22:36 WET; `origin/main` em `d6a06bd`, confirmado com `git ls-remote`). O commit que regista esse envio (`4655138`) e os da REV-104 foram enviados a pedido (2026-11-30, 23:16 WET; `origin/main` em `00015cd`, confirmado com `git ls-remote`). O commit que regista esse envio (`7d3d46c`) e as correções da REV-104 (primeira pessoa, Anexo B, declaração do guia) foram enviados a pedido (2026-11-30, 23:26 WET; `origin/main` em `5fc7550`, confirmado com `git ls-remote`). O commit que regista esse envio (`14fb1a7`), a REV-105 e as correções seguintes da REV-104 foram enviados a pedido (2026-12-01, 00:02 WET; `origin/main` em `b53d35d`, confirmado com `git ls-remote`). O commit que regista esse envio (`b4681a6`) e os da REV-106 foram enviados a pedido, com a etiqueta `antes-reorganizacao-pastas` (2026-12-01, 00:12 WET; `origin/main` em `aa0c4ad`, confirmados com `git ls-remote`). O commit que regista esse envio (`cbce63b`) e os da REV-107 foram enviados a pedido (2026-12-01, 00:27 WET; `origin/main` em `db348b3`, confirmado com `git ls-remote`). O commit que regista esse envio e os da REV-108 foram enviados a pedido (2026-12-01, 00:33 WET; `origin/main` em `fa92f24`, confirmado com `git ls-remote`). O commit que regista esse envio e os da REV-109 foram enviados a pedido (2026-12-01, 00:40 WET; `origin/main` em `f3277ab`, confirmado com `git ls-remote`). O commit que regista esse envio (`2171d61`) e os da REV-110 foram enviados a pedido (2026-12-01, 00:54 WET; `origin/main` em `37e65dc`, confirmado com `git ls-remote`). O commit que regista esse envio (`ac60590`) e os da REV-111 foram enviados a pedido (2026-12-01, 01:01 WET; `origin/main` em `395a449`, confirmado com `git ls-remote`). O commit que regista este envio é só local: envio só a pedido. Para confirmar: `git status -sb`.
- **Próximo passo:** a leitura do relatório pelo utilizador e os ajustes que dela saírem.

Mensagem sugerida para abrir a nova conversa: «Lê o AGENTS.md e o documentacao/processo/handoff.md e diz-me o ponto de situação.»

## Como retomar (ler por esta ordem)

1. `AGENTS.md`: regras fixas (o `CLAUDE.md` manda lê-lo antes de qualquer ação).
2. Este ficheiro (`documentacao/processo/handoff.md`).
3. O topo do `documentacao/processo/PROGRESS.md` (estado, decisões, pendências).
4. `documentacao/latex/relatorio/relatorio_pt.tex` ou o PDF em `documentacao/latex/relatorio/build/relatorio_IACH_DINIS_ROSA.pdf`.
5. Só se for preciso: `documentacao/processo/00` (modelos, protocolos, acesso e referências verificadas), `documentacao/processo/01` (dados) e `documentacao/processo/REVISION_LOG.md`.
6. Antes de agir: `git status -sb`, `git log --oneline -10`, os testes e ver se há um vigilante do LaTeX a correr (o utilizador pode ter alterado o `.tex`).

## Última validação (2026-11-30)

| Verificação | Resultado | Hora (WET) |
|---|---|---|
| REV-115 (2026-12-18, fork): guia (`pdflatex` duas vezes); relatório (`watch_latex.sh --once`); comparação do texto do PDF com a cópia de entrega anterior; metadados das licenças dos 113 pacotes do ambiente. Testes não corridos (só documentação) | guia 9 páginas e relatório 33, sem erros nem `??`; só mudou a entrada `LICENSE` do Anexo D; sem GPL/LGPL/AGPL (só MPL-2.0 em `certifi` e `fqdn`) | 22:29 a 22:35 |
| REV-112 (2026-12-01, fork): `pytest` antes da alteração; guia (`pdflatex`); relatório (`watch_latex.sh --once`) | 281 passaram; 9 páginas sem erros; 33 páginas sem `??`, p. 1 a 24 com texto igual, p. 28 revista em imagem | 20:13 a 20:20 |
| `reproducao.ipynb` no projeto | 15 551 valores e 13 números do relatório iguais | 13:33 |
| `reproducao.ipynb` num clone limpo (CSV copiado) | o mesmo resultado | 13:39 |
| Treino repetido | pesos idênticos em J0, J50 e baseline até à época 5 | 13:34 |
| `pytest tests/` | 265 passaram; no clone sem dados, 264 e 1 saltado | 13:39 |
| Relatório (`watch_latex.sh --once`) | 10 páginas, sem `??`, 662 números de linha nas margens | 13:38 |
| Guia (`pdflatex`) | 12 páginas, sem erros | 13:43 |
| Exemplo do README, `nbconvert --to html` e `pytest` | correram; 265 passaram | 13:44 |
| Depois da REV-091: `pytest tests/` | 265 passaram | 15:26 |
| Depois da REV-091: import dos 42 módulos e `--help` dos 10 programas com argparse | sem erros | 15:27 |
| Depois da REV-091: `reproducao.ipynb` (cópia na pasta temporária) | «RESULTADOS REPRODUZIDOS» (15 551 e 13) | 15:28 |
| Depois da REV-091: exemplo do README; guia (`pdflatex`) | correu; 13 páginas sem avisos, revisto em imagem | 15:29 a 15:30 |
| REV-092: relatório (`watch_latex.sh --once`), galeria, guia e `pytest` | 10 páginas sem `??`, texto igual ao anterior; 13 páginas sem avisos; 265 passaram | 15:57 a 15:59 |
| REV-093: relatório com `-jobname`, galeria, guia e `pytest` | `build/` só com `relatorio_IAHC_DINIS_ROSA.pdf`, 10 páginas sem `??`, texto igual; 13 páginas sem avisos; 265 passaram | 16:00 a 16:01 |
| REV-094: `src/pipeline.ipynb` (`nbconvert --inplace`), `TREINAR = True` no J50, `reproducao.ipynb` numa cópia, `pytest`, guia | correram; números do relatório; 272 passaram; 13 páginas sem avisos | 16:10 a 16:30 |
| REV-095: `pytest tests/` antes e depois de dividir `tests/` em pastas | 272 recolhidos e a passar, nenhum saltado | 16:41 a 16:44 |
| REV-096: relatório, guia e investigação compilados nas pastas novas; galeria; `pytest`; `reproducao.ipynb` numa cópia | 10 páginas sem `??`, texto igual; 13 sem avisos; 17, texto igual; 272 passaram | 16:57 a 17:01 |
| REV-097: `pytest`; import dos 53 módulos e `--help` dos 10 programas; `reproducao.ipynb` e `codigo/src/pipeline.ipynb` numa cópia; relatório, guia, investigação e galeria | 272 passaram; sem erros; «RESULTADOS REPRODUZIDOS» (15 551 e 13), pipeline sem erros; 10 páginas sem `??`, texto igual ao PDF de entrega; 14 sem avisos; 17, texto igual; 12, muda só a ligação | 17:55 a 18:03 |
| REV-098: `pipeline.ipynb` num clone limpo, sem `data/` nem `results/`; `pytest`; guia | descarga do Zenodo com MD5 confirmado, pastas criadas, sem erros (2 min 32 s), saídas iguais do passo 2 em diante; 274 passaram; 14 páginas sem avisos | 18:12 a 18:15 |
| REV-099: notebook (`nbformat.validate`), `pytest`, guia | válido; 274 passaram; 14 páginas sem avisos | 18:23 |
| REV-104: galeria regenerada, relatório (`watch_latex.sh --once`), guia e estudo (`pdflatex`), `pytest` | relatório 26 páginas sem `??`, revisto em imagem (p. 1, 5, 9, 10); guia 9 e estudo 10 sem erros; galeria 6; 276 passaram | 23:00 a 23:08 |
| REV-103: galeria regenerada, relatório (`watch_latex.sh --once`), `pytest` | galeria 6 páginas; relatório 25 páginas sem `??` nem linhas largas, revisto em imagem; 276 passaram | 22:24 a 22:33 |
| REV-102: relatório (`watch_latex.sh --once`), guia e estudo, galeria regenerada, `pytest` | 32 páginas sem `??`; páginas 1 a 9 iguais às de antes da REV-101 salvo «Anexo C» nas páginas 3 e 5; sem avisos; 276 passaram | 22:12 a 22:18 |
| REV-101: relatório (`watch_latex.sh --once`), guia e estudo (`pdflatex`), galeria (`build_trip_gallery_pdf`), comparação de páginas e de palavras, `pytest` | 40 páginas sem `??`, páginas 1 a 9 iguais píxel a píxel às anteriores; guia 9 e estudo 10 páginas sem avisos; galeria 13; nenhum texto perdido; 276 passaram | 21:58 a 22:07 |
| REV-100: notebooks em pastas mínimas; `nbconvert` a partir da raiz; programas numa cópia (treinos a 1 época); `pytest`; guia | sem erros (reprodução 15 551 e 13); 23 s e 51 s; todos correram; 274 passaram; 14 páginas | 18:27 a 18:38 |

Não testado: instalação num ambiente novo, treino completo da baseline (162 épocas), Windows, macOS, outra máquina; o estado do GitHub não foi consultado. O que mudar depois destas horas **não foi** validado por este handoff.

## Cronologia dos commits desta conversa

| Commit | Data e hora | Assunto |
|---|---|---|
| (este) | 2026-12-18 22:35 | LICENSE: todos os direitos reservados, no lugar da MIT e da CC BY (REV-115), no branch `fork` |
| `83751fd` | 2026-12-06 20:33 | Material para a defesa: apresentação, notas do orador e explicação do código (REV-113), no branch `fork` |
| `d63943e` | 2026-12-01 20:20 | Acrescenta o LICENSE: MIT para o código, CC BY 4.0 para o resto (REV-112), no branch `fork` |
| `422d4d6` | 2026-11-30 22:19 | Tira o guia do relatório e passa a galeria para o fim (REV-102) |
| `14d47ed` | 2026-11-30 22:09 | Regista o envio da REV-101 e da etiqueta antes-anexos-b-c-d |
| `cf914a0` | 2026-11-30 22:07 | Regista a REV-101 (anexos B a D) |
| `7c9c20b` | 2026-11-30 22:07 | Junta a galeria, o guia e o estudo ao relatório como anexos (REV-101) |
| `53fa8ab` | 2026-11-30 22:07 | Gera a galeria no modelo IJCAI com o texto à parte (REV-101) |
| `3afe641` | 2026-11-30 22:07 | Passa o guia e o estudo dos agentes ao modelo IJCAI (REV-101) |
| `3096439` | 2026-11-30 18:38 | Diz que pastas são precisas e como correr tudo pela linha de comandos (REV-100) |

Os commits da REV-103 e da REV-104 vêm a seguir. Os anteriores veem-se com `git log`.

## Estado e resultados

Dataset: 123 viagens, 1 026 279 pontos; divisão por viagem, seed 42: treino 87 (713 854), teste 18 (103 409), validação 18 (209 016). Fonte: Zenodo (Song Wu, CC BY 4.0).

| Resultado | Valor | Conjunto |
|---|---|---|
| Baseline (época 162, limiar 0,65) | exatidão 94,7 % | `test` (otimista) |
| Baseline, medição final | exatidão 94,4 % (classe maioritária: 83,2 %) | `validation` |
| J0 (época 8, limiar 0,60) e J50 (época 4, limiar 0,75) | 93,4 % e 93,7 %; J50 fragmenta menos | `test` |
| Filtro de 301 pontos (só a baseline) | 94,4 % → 94,8 %; segmentos de pesca previstos 486 → 32 (reais 18); piora 7 de 18 viagens | `validation`, **não independente** |

RQ1: as janelas não superam a viagem completa. RQ2: o filtro reduz muito a fragmentação. RQ3: sem resposta. Critérios de sucesso: (i) cumprido com ressalvas, (ii) em parte, (iii) não.

## O relatório

**Ordem:** resumo; 1 Introdução; 2 Trabalho relacionado; 3 Dados e preparação; 4 Método; 5 Protocolo experimental; 6 Resultados e discussão; 7 Limitações, ética e dimensão humana; 8 Conclusões e trabalho futuro; referências (página 9); Anexo A, pormenores do janelamento e Tabela 6 (página 10); Anexo B, comparação dos fluxos com agentes (10 a 19, num grupo); Anexo C, galeria de viagens (19 a 25, cada viagem numa coluna do texto, REV-103). Dentro dos anexos B e C as secções descem um nível (`\anexoDesceNivel`).

**Onde estão os elementos:** p. 3 Figura 1; p. 4 Figuras 2 e 3 e Tabela 1; p. 6 Tabela 2 e Figuras 4 e 5; p. 7 Figuras 6 e 7 e Tabelas 3 e 4; p. 8 Figura 8 e Tabela 5; p. 10 Tabela 6.

**Cópia de entrega:** `documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf`; copiar de `documentacao/latex/relatorio/build/` sempre que o relatório mudar. O relatório indica o repositório e os notebooks na Secção 5.7 (REV-104).

**Compilar:** `bash documentacao/latex/relatorio/watch_latex.sh` (local, não versionado; recompila `relatorio_pt.tex` para `documentacao/latex/relatorio/build/relatorio_IACH_DINIS_ROSA.pdf` com `-jobname`) ou os comandos do `README.md`. Compilar o `.tex` sem `-jobname` (por exemplo, num editor) dá `relatorio_pt.pdf`, com o nome errado. O vigilante só reage a `relatorio_pt.tex` e `references.bib`: depois de gerar macros ou figuras, ou de mudar um `*_corpo.tex` dos anexos, correr `bash documentacao/latex/relatorio/watch_latex.sh --once` ou reiniciá-lo (e compilar também o PDF separado). Com um vigilante a correr, **não** compilar à mão para `documentacao/latex/relatorio/build/`.

**Disposição (frágil; rever depois de mexer em texto ou figuras):**
- No preâmbulo, `\dbltopfraction` 0,95, `\textfraction` 0,25 e contadores de flutuantes (REV-080, 081).
- O bloco da Figura 8 está no ficheiro **antes** da subsecção que a cita, de propósito.
- A Tabela 6 e a legenda estão numa `minipage`, para não se separarem.
- Os anexos vêm depois de `\bibliography`, com `\clearpage`.
- Verificar: 33 páginas desde a REV-106 (referências e Anexos A e B na 10, C na 20, D na 25), sem `??`, páginas 1 a 9 iguais às anteriores se só mudarem os anexos, e números de linha fora das colunas (com `pdftotext -bbox`, a posição horizontal fica antes de 53 pt ou depois de 559 pt). Para comparar disposições, usar uma cópia de `documentacao/latex/relatorio/` numa pasta temporária.

**Números e figuras** (nunca escrever à mão um número empírico):

| Ficheiro em `documentacao/latex/relatorio/` | Gerado por (programa em `codigo/src/ais/<pasta>/`; ver `codigo/src/ais/README.md`) |
|---|---|
| `generated/resultados.tex` | `build_final_results` |
| `generated/resultados_janelas.tex` | `build_window_results` |
| `figures/janelas_viagens_baseline.png`, `janelas_linha_temporal_baseline.png`, `janelas_perda.png` | `build_window_results --report-figures-only` |
| `generated/resultados_validacao.tex`, `figures/validacao_resumo.png` | `build_validation_results` |
| `figures/validacao_resumo.png` (só a matriz e a exatidão por viagem) | `build_validation_results --summary-figure-only` (lê o resumo da validação; autorização `validation_report_figure_comma.json`, REV-109) |
| `figures/validacao_pior_viagem.png` | `build_validation_results --worst-trip-figure-only` |
| `generated/resultados_posproc.tex`, `figures/posproc_viagem.png` | `build_postproc_results` |
| `figures/posproc_resultados.png` | `build_postproc_results --results-figure-only` (não lê previsões) |
| `figures/posproc_viagem.png` (só a linha temporal) | `build_postproc_results --trip-figure-only` (lê as previsões guardadas da validação; autorização `validation_report_figure_postproc.json`, REV-107) |
| `generated/resultados_posproc_v1.tex` | `build_postproc_results --first-version-only` |
| `generated/resultados_buracos.tex` | `build_window_analysis_macros` |
| `figures/posproc_janela.png` | `plot_postprocessing_kernel` (dados sintéticos) |

As figuras do esquema e da CNN são TikZ no próprio `.tex`. Os programas que leem previsões guardadas dos conjuntos reservados pedem autorização em `codigo/configs/authorizations/` e registam a leitura: não os correr sem pedido do utilizador. As figuras antigas sem uso saíram em REV-089 (os programas voltam a gerá-las se correrem).

**Decisões sobre o texto (não mudar sem pedido):**
- **Resumo (REV-068):** sem «este resultado não vem de uma medição independente»; a ressalva mantém-se no corpo.
- **Filtro (REV-069):** 13 pontos primeiro (ganho pequeno, não piorou no total) e depois 301; a frase do resumo começa por «Sobre as previsões dessa medição».
- **Nome (REV-072):** «baseline», nunca «referência», para o modelo da viagem completa.
- **Anexos (REV-082):** depois das referências, por escolha do utilizador, sabendo que as instruções do IJCAI os põem antes.

**Não reintroduzir** (corrigido em REV-065):
- o resultado do filtro como medição independente, ou «medido uma única vez»;
- que a janela de 301 foi escolhida comparando várias dimensões (o efeito no `test` só se mediu **depois** da escolha, sem regra declarada antes);
- o critério da medição final como declarado antes de se conhecerem os resultados do `test`;
- a menor fragmentação de J50 como efeito só da sobreposição (limiar, época e passos também diferem);
- «até cerca de 20 % da captura mundial» (não está em Agnew) ou o artigo de Cheng como deteção de pesca.

**Bibliografia:** verificação em `documentacao/processo/00` §9. `ferreira2022full` é a entrada que o relatório usa. Shneiderman, Guo e Lundberg só foram confirmados pelos resumos no arXiv.

## A galeria de viagens

| Ficheiro em `viagens/` | Gerado por |
|---|---|
| `README.md`, `teste/*.png`, `validacao/*.png`, `proveniencia.json` | `build_trip_gallery` (lê previsões guardadas do `test` e do `validation`; precisa das autorizações `*_trip_gallery.json`) |
| `galeria_viagens.tex`, `galeria_viagens.pdf` | `build_trip_gallery_pdf` (só a partir da página; correr depois do anterior) |

- Teste: real, baseline, J0, J50 e baseline + pós-processamento. Validação: real, baseline e baseline + pós-processamento. O filtro aplica-se só à baseline.
- Por ordem crescente de exatidão da baseline.
- `build_trip_gallery_pdf` escreve também `viagens/galeria_corpo.tex`, o texto do Anexo C, o último (REV-101, REV-102).
- O Anexo C liga a `viagens/galeria_viagens.pdf` no ramo `main`: **não mover nem renomear** esse ficheiro.

## Reprodução

- `reproducao.ipynb` chama `codigo/src/ais/reproducao/reproduce.py`. `codigo/modelos/` é gerado por `ais.reproducao.export_reference` a partir de `results/` (não editar à mão).
- Se se mudar o código de avaliação, correr de novo o notebook e confirmar «RESULTADOS REPRODUZIDOS»:

```bash
iach-ais-venv-4/bin/jupyter nbconvert --to notebook --execute --inplace reproducao.ipynb
```

- A leitura do `test` e do `validation` pelo notebook está coberta por `codigo/configs/authorizations/reproducao.json`; não serve para mais nada.
- `codigo/src/pipeline.ipynb` chama `codigo/src/ais/reproducao/pipeline.py` e lê o `test` e o `validation` com `codigo/configs/authorizations/pipeline.json` (mesmas condições). Executar de novo depois de mudar o código: `iach-ais-venv-4/bin/jupyter nbconvert --to notebook --execute --inplace codigo/src/pipeline.ipynb`.

## Proposta anterior

Em LaTeX já só existe na etiqueta `proposta-pt-v1`. `documentacao/latex/relatorio/proposta_IACH_DINIS_ROSA.pdf` é a entregue ao professor e não se altera.

## Decisões vigentes

A lista completa está no topo do `documentacao/processo/PROGRESS.md`. As que mais pesam:

- `test` seleciona, `validation` mede; o `validation` está gasto. **Não voltar a correr** `select_on_test`, `select_windows_on_test`, `final_validation` nem `postproc_validation`.
- Baseline, J0 e J50 fechadas. Sem novos treinos sem decisão do utilizador.
- Relatório: máximo 15 páginas (alvo 13 ou menos), contadas até às referências: os anexos ficam de fora (REV-101); título mantido; «Figura» e «Tabela» em português; números de linha até à versão final.
- Perguntas de investigação, objetivos e critérios de sucesso não mudam depois dos resultados (na REV-072 mudou só o nome do modelo).
- Explicabilidade, calibração e *dashboard*: «previstos, não concluídos nesta fase».
- Documentação: ficam só `documentacao/processo/00` e `documentacao/processo/01`.
- **Cores:** a regra (AGENTS §8) manda marcar a cor, com `\revtext{revNNN}{…}`, o texto novo ou substituído no `.tex`. O utilizador mandou usar preto na REV-072 e na REV-076 («só desta vez») e passou a preto o texto da REV-078; o relatório está todo a preto. Antes da próxima alteração de texto, **perguntar** se quer cor ou preto. Mudanças só de disposição não têm texto para colorir. As REV-101 a REV-103 ficaram a preto, por decisão do utilizador. A REV-104 está a azul `#0057D9`, a pedido («para eu ver onde alteraste»); perguntar antes da entrega se passa a preto. A REV-105 está a laranja `#E8590C`. A REV-106 está a roxo `#9C36B5`, a REV-107 a verde `#0CA678` e a REV-108 (sem texto no LaTeX) tem o ciano `#1098AD`. A REV-109 (sem texto no LaTeX) tem o verde-relva `#5C940D`. A REV-110 está a rosa `#D6336C`. A REV-111 pôs tudo a preto. A REV-112 tem o Índigo-vivo `#364FC7` (o utilizador escolheu cor; `\revtext` continua sem pintar). A REV-113 (material da defesa, documentos novos a preto) tem o ocre-escuro `#9C6500`. A REV-114 (docstrings, sem texto no LaTeX, feita no `main`) tem o azul-aço `#1C5D99`. A REV-115 (LICENSE, branch `fork`) tem o Verde-petróleo `#0B7285`, com `\revtext` sem pintar. A REV-116 (etiqueta, sem texto no LaTeX) tem o Terracota `#C2410C` a REV-117 (junção, sem texto no LaTeX) o Violeta `#5F3DC4` a REV-118 (envio e repositório público) o Bege-tostado `#B08968` e a REV-119 (worktree apagado) o Verde-azeitona `#6B8E23`. **Próximo ID livre: REV-120.**

## Em aberto (nada disto bloqueia)


- **Enunciado:** não está no projeto e não foi visto; convém confirmar se diz alguma coisa sobre a ordem dos anexos.
- Pequenas coisas de aspeto assinaladas ao utilizador ou notadas, sem decisão: a Figura 3 escreve «50.2» e «0.65» com ponto; a linha temporal da Figura 8 diz «antes» e «depois» em vez de «baseline» e «baseline + pós-processamento»; a legenda da Tabela 4 ainda diz «teste (otimista)», sem a explicação que a Tabela 6 ganhou; nas listagens do kit (Anexo B) alguns números de linha sobrepõem-se (desaparece quando se retirarem os números de linha).
- Restantes pontos da revisão (REV-106): 1.8 (Figura 3 com ponto decimal; Figura 8 com «antes/depois», que precisa de autorização para ler as previsões guardadas da validação; legenda da Tabela 4); 1.9 (metadados do PDF); 3.2 (LICENSE, feito na REV-112, no branch `fork`); 4.1 (instalação do zero); 4.2 (aviso Windows/macOS no README); cores para preto antes da entrega. O 2.1 (enunciado) e o 2.3 (acesso do professor) ficam com o utilizador; sigla IACH e etiqueta `antes-reorganizacao-pastas` feitas.
- Limitações dos dados: CRS (hipótese WGS84), 128 contra 123 trajetórias, fiabilidade das anotações, cálculo de `distanceToShore`.
- Arrumação técnica opcional: testes dos programas de treino e de figuras; unificar `class_metrics`.

## Ficheiros principais

| Área | Ficheiros |
|---|---|
| Regras | `AGENTS.md`, `CLAUDE.md`, `README.md` |
| Registos | `documentacao/processo/PROGRESS.md`, `documentacao/processo/REVISION_LOG.md`, `documentacao/processo/handoff.md` |
| Entrega | `codigo/src/pipeline.ipynb`, `reproducao.ipynb`, `codigo/modelos/`, `documentacao/latex/relatorio/relatorio_IACH_DINIS_ROSA.pdf`, `viagens/` |
| Relatório | `documentacao/latex/relatorio/relatorio_pt.tex`, `references.bib`, `figures/`, `generated/` |
| Documentação | `documentacao/processo/00`, `documentacao/processo/01`; arquivo na etiqueta `docs-historico-v1` (`documentacao/processo/00` §11) |
| Código | `codigo/src/ais/`, uma pasta por parte do trabalho, cada uma com `README.md`; resumo e nomes antigos em `codigo/src/ais/README.md` |
| Configuração | `codigo/configs/` e `codigo/configs/authorizations/` |
| Só nesta máquina (não vão para o git) | `data/`, `results/` (modelos, previsões, `access_log.jsonl`), `iach-ais-venv-4/`, os PDF de `documentacao/bibliografia/`, `documentacao/latex/relatorio/build/`, `documentacao/latex/relatorio/watch_latex.sh` |

## Comandos úteis (a partir da raiz)

```bash
git status -sb
```

```bash
iach-ais-venv-4/bin/python -m pytest codigo/tests/
```

```bash
bash documentacao/latex/relatorio/watch_latex.sh
```

```bash
iach-ais-venv-4/bin/python -m ais.galeria_viagens.build_trip_gallery_pdf
```

## O que falhou ou exigiu correção (nesta conversa)

- PDF com números de linha entre as colunas: poucas passagens de compilação. A validação só via erros e páginas; **rever também as páginas em imagem**.
- Compilar à mão para `documentacao/latex/relatorio/build/` com o vigilante a correr estragou uma compilação.
- Chamei «página 7» à 8: confirmar a página com `pdftotext` antes de a nomear.
- A galeria ficou com 3,5 MB, acima do estimado.
- Pesquisas na Web apontaram para endereços errados (outros artigos): confirmar lendo a página. A regra do IJCAI sobre anexos foi confirmada nas instruções de 2019 e no kit de 2027; as de 2026 não foram lidas.
- Horas: usar sempre `date`.

## O que fazer a seguir

1. A leitura do utilizador da REV-104 (em especial a declaração de uso de agentes de IA) e os restantes pontos da revisão (REV-105).
2. Se pedido: os pontos de «Em aberto».
3. **Push:** só a pedido. Antes de enviar, ver o que vai (`git log '@{u}..HEAD'`); depois confirmar com `git ls-remote`.

## Regras a não esquecer

- Desenvolvimento só com treino ou dados sintéticos. `test` e `validation` só com autorização explícita, escrita em `codigo/configs/authorizations/`; uma flag no código não é autorização.
- Todo o número usado como evidência vem de código versionado (AGENTS §10); no LaTeX, só por macros geradas. Valores externos levam citação.
- **Push (REV-055):** se o utilizador pede, enviar sem mais perguntas; por iniciativa própria, nunca. Sem `--force`.
- Explicar comandos e alterações antes de os fazer; comunicar em português de Portugal; funções e variáveis em inglês.
- No fim de cada interação com alterações: `documentacao/processo/PROGRESS.md` e `documentacao/processo/REVISION_LOG.md`, e confirmar que `README.md`, `documentacao/processo/00` e `01` e o relatório não se contradizem.
- Commits por tema, com mensagem completa e a linha de coautoria.

## Preferências do utilizador observadas

- Para uma mudança grande quer primeiro a explicação e o **plano**, e diz para esperar pelo sim; depois dá autonomia.
- Pede opinião («se for boa ideia, faz»; «se discordares, contraria-me»): responder com franqueza antes de aplicar.
- Revê o PDF visualmente e pede correções de disposição, uma de cada vez; gosta de páginas cheias e de figuras antes dos anexos.
- Costuma autorizar o envio depois de ver o PDF; pode alterar ele próprio o `.tex` e pedir para incluir no commit.
- Pode acompanhar a conversa noutro dispositivo: enviar-lhe o PDF quando mudar.
- Quer sempre uma forma de voltar atrás antes de reescrever ou apagar.
- Gosta de resultados em tabelas e imagens, com o porquê, em linguagem simples.
- Numa sessão anterior preferiu delegar trabalho pesado na Abacus (nunca o OpenCode), só com código e descrições, **nunca dados**.
