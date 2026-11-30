# 3. Partes comuns da CNN (`cnn_comum/`)

O que a baseline (`modelo_baseline/`) e as janelas (`modelo_janelas/`) partilham: a preparação das sequências, a rede, o treino e a inferência. São todos ficheiros de biblioteca: não se correm, são importados.

| Ficheiro | O que faz |
|---|---|
| `data.py` | Lê o treino com segurança (recusa outros conjuntos), valida a base, constrói uma sequência por viagem com os 7 canais (4 características normalizadas + 3 máscaras) e ajusta o normalizador só no treino. |
| `model.py` | A CNN 1D: três convoluções de kernel 5, devolve logits (sem sigmoide), campo recetivo de 13 pontos. |
| `training.py` | Perda (BCE com logits), otimizador Adam, uma época de treino e o ciclo de treino completo. |
| `inference.py` | Probabilidade de pesca por ponto (sigmoide aplicada aqui, uma vez) e a classe prevista com um limiar. |
| `artifacts.py` | Guarda e carrega checkpoints (pesos, configuração, ordem dos canais, normalizador, época). |
| `config.py` | Lê e valida a configuração JSON do treino (`codigo/configs/phase1_select.json`). |
| `utils.py` | Seed e determinismo, e escolha do dispositivo (CPU). |
| `checks.py` | Teste rápido: o modelo faz um passo de treino numa cópia, com gradientes finitos. |
