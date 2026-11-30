# 2. Limpeza dos dados (`limpeza_dados/`)

Constrói a base limpa de cada conjunto: copia as bases do CSV (`x`, `y`, `t`, `distanceToShore`) e recalcula, dentro de cada viagem, o intervalo de tempo, a distância, a velocidade, o rumo e a variação de rumo. As verificações de unidades e a contagem de anomalias usam **só o treino**.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `build_clean_dataset.py` | programa | Base limpa em `data/123_fishing_trajs_clean_{train,validation,test}.parquet` (`--split train\|validation\|test`). |
| `check_units_train.py` | programa | Verifica unidades e convenções (metros, segundos, nós, graus) no treino. |
| `count_anomalies_train.py` | programa | Conta saltos de velocidade e inversões de rumo por viagem no treino. Só diagnóstico: não remove nada. |

Exemplo: `iach-ais-venv-4/bin/python -m ais.limpeza_dados.build_clean_dataset --split train`
