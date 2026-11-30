# 4. Modelo baseline: CNN sobre a viagem completa (`modelo_baseline/`)

A CNN recebe cada viagem inteira de uma vez. Treina-se só com o treino, escolhe-se a época e o limiar no `test`, congela-se o modelo e geram-se os números do relatório. A rede e o treino em si estão em `cnn_comum/`.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `train_baseline.py` | programa | Treina a CNN sobre a viagem completa: `train_baseline codigo/configs/phase1_select.json`. |
| `select_on_test.py` | programa | Escolhe a época e o limiar no `test`. **Não repetir** (abriu o `test`). |
| `freeze_baseline.py` | programa | Congela o modelo escolhido em `results/baseline_frozen/`, com hashes para confirmar que não muda. |
| `build_final_results.py` | programa | Macros `documentacao/latex/relatorio/generated/resultados.tex` e figuras `final_*.png` (estas não entram no relatório). Tem também o estilo dos gráficos (cores, formato dos números) usado pelos outros programas de figuras. |

Ordem: `train_baseline` → `select_on_test` → `freeze_baseline` → `build_final_results`.
