# 6. Avaliação (`avaliacao/`)

Como se mede e como se escolhe, para todos os modelos, e a porta de acesso aos conjuntos reservados.

| Ficheiro | Tipo | O que faz |
|---|---|---|
| `metrics.py` | biblioteca | Métricas por ponto: exatidão, precisão, sensibilidade e F1 de cada classe. |
| `segments.py` | biblioteca | Corta as previsões em segmentos (blocos seguidos da mesma classe) e compara-os com os reais (IoU temporal ≥ 0,5). Só mede: não altera previsões. |
| `segment_metrics.py` | programa | Métricas por segmento a partir de um CSV de previsões: `segment_metrics previsoes.csv`. |
| `selection.py` | biblioteca | Regras de escolha declaradas antes: época com menor perda; limiar com melhor F1 médio. |
| `reserved.py` | biblioteca | Acesso controlado ao `test` e ao `validation`: só abre com uma autorização em `codigo/configs/authorizations/` e regista cada leitura em `results/access_log.jsonl`. |
