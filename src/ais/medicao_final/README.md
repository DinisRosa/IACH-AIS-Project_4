# 7. Medição final no `validation` (`medicao_final/`)

Com os três modelos congelados, escolhe-se o modelo a medir e mede-se **uma só vez** no `validation`.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `final_validation.py` | programa | A medição única no `validation`. **Não repetir**: o `validation` só se abre uma vez e uma segunda abertura é recusada. |
| `build_validation_results.py` | programa | Macros `resultados_validacao.tex` e figuras `validacao_*.png`, a partir dos resultados guardados; com `--worst-trip-figure-only`, só a linha temporal da pior viagem (exige autorização e regista a leitura). |
