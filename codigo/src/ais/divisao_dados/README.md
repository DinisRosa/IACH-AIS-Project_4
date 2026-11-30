# 1. Divisão dos dados (`divisao_dados/`)

Divide as 123 viagens em treino, teste e validação (70/15/15, pelo ID completo da viagem, seed 42) **antes** de qualquer exploração, e confirma que a divisão está certa. Estes programas só leem a coluna `id` do CSV ou o manifesto.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `create_split_manifest.py` | programa | Cria `codigo/manifests/split_manifest_seed42.csv` (viagem → conjunto). Não refazer: o manifesto está versionado. |
| `verify_trip_count.py` | programa | Confirma as 123 viagens e que todas estão no manifesto. |
| `count_shared_vessels.py` | programa | Conta navios com viagens em mais de um conjunto (só lê o manifesto). |

Exemplo: `iach-ais-venv-4/bin/python -m ais.divisao_dados.verify_trip_count`
