# 5. Modelos com janelas: J0 e J50 (`modelo_janelas/`)

A mesma CNN da baseline, mas treinada e aplicada sobre janelas de 64 pontos. J0 e J50 usam **o mesmo código**; só muda a configuração:

- J0: janelas sem sobreposição (passo 64), `codigo/configs/windows_j0.json`;
- J50: janelas com 50 % de sobreposição (passo 32), `codigo/configs/windows_j50.json`.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `windows.py` | biblioteca | Corta cada viagem em janelas (sem atravessar viagens), treina por lotes de janelas com máscara no enchimento e junta as previsões das janelas numa previsão por ponto. |
| `train_windows.py` | programa | Treina J0 ou J50: `train_windows codigo/configs/windows_j0.json` (ou `windows_j50.json`). |
| `select_windows_on_test.py` | programa | Escolhe a época e o limiar de J0 e J50 no `test` e mede por segmento. **Não repetir** (abriu o `test`). |
| `build_window_results.py` | programa | Macros `resultados_janelas.tex` e figuras `janelas_*`; com `--report-figures-only`, só as três figuras do relatório (exige autorização e regista o acesso). |

Ordem: `train_windows` (J0 e J50) → `select_windows_on_test` → `build_window_results`.
