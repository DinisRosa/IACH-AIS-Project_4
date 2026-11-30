# 10. Reprodução (`reproducao/`)

O que os dois notebooks usam: `codigo/src/pipeline.ipynb` mostra o projeto a correr, passo a passo; `reproducao.ipynb` repete os resultados do relatório com os modelos congelados e confere-os.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `pipeline.py` | biblioteca | Funções de `codigo/src/pipeline.ipynb`: resumo dos dados e da divisão, exemplo da limpeza, descrição da rede e das janelas, treino (ou uso dos modelos já treinados), comparação dos três modelos, medição final, janela gaussiana e gráfico de uma viagem à escolha. O teste e a validação leem-se com `codigo/configs/authorizations/pipeline.json`. |
| `reproduce.py` | biblioteca | Funções dos notebooks: obter os dados (`get_dataset`: usa `data/123_fishing_trajs.csv` se existir; se não, cria `data/` e descarrega o CSV do Zenodo, confirmando o MD5) e prepará-los, carregar os modelos de `codigo/modelos/`, prever e comparar com os valores de referência. Chama as mesmas funções das execuções originais. |
| `export_reference.py` | programa | Copia os modelos congelados de `results/` para `codigo/modelos/` e grava os valores de referência que o notebook confere. |

Uso em Python: `from ais.reproducao import reproduce as rp` (exemplo no `README.md` da raiz).
