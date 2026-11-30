# 10. Reprodução (`reproducao/`)

O que o notebook `reproducao.ipynb` usa para repetir os resultados do relatório com os modelos congelados e conferi-los.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `reproduce.py` | biblioteca | Funções do notebook: descarregar e preparar os dados, carregar os modelos de `modelos/`, prever e comparar com os valores de referência. Chama as mesmas funções das execuções originais. |
| `export_reference.py` | programa | Copia os modelos congelados de `results/` para `modelos/` e grava os valores de referência que o notebook confere. |

Uso em Python: `from ais.reproducao import reproduce as rp` (exemplo no `README.md` da raiz).
