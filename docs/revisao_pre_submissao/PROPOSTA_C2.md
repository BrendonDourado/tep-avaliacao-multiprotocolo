# Proposta técnica: experimento C2

**Validação interna do early stopping do gradient boosting por trajetórias**

**Status:** proposta. **Nenhum treinamento foi iniciado.** Este experimento depende de aprovação.

## 1. Pergunta

No PU, o HistGradientBoosting interrompeu o treino usando uma validação interna formada por **10% das amostras**, sorteadas individualmente. Amostras da mesma trajetória são correlacionadas, então essa validação não é independente do conjunto de ajuste.

A pergunta é: **quanto mudam o ponto de parada e o desempenho no teste quando a validação interna é formada por trajetórias inteiras?**

Não há hipótese de direção. A literatura sugere que a validação por amostras *pode* atrasar ou adiantar a parada, e este experimento mede o efeito, seja ele qual for.

## 2. Situação atual (controle, sem retreino)

Dados lidos dos modelos `GB_s*.joblib` já salvos:

| Semente | `n_iter_` | Melhor iteração (perda na validação interna) | F1 macro no teste (pós-falha) |
|---|---|---|---|
| 42 | 127 | 107 | 0,8098 |
| 123 | 130 | 110 | 0,8069 |
| 2024 | 118 | 98 | 0,8102 |

## 3. Desenho

| Elemento | Controle (já existe) | Tratamento C2 |
|---|---|---|
| Configuração | η = 0,05; 63 folhas; `max_iter` = 500; `n_iter_no_change` = 20; `scoring="loss"` | idêntica |
| Validação interna | 10% das **amostras**, sorteio do scikit-learn (`validation_fraction=0.1`) | 10% das **trajetórias** de cada classe: 50 das 500 por classe |
| Conjunto de ajuste | 90% das amostras (≈ 4,73 M) | 90% das trajetórias (≈ 4,73 M amostras), mesma proporção |
| Sementes | 42, 123, 2024 | 42, 123, 2024 |
| Mecanismo | `early_stopping=True`, `validation_fraction=0.1` | `fit(X_fit, y_fit, X_val=X_val, y_val=y_val)` com `early_stopping=True` |
| Avaliação | teste completo, três convenções | idem, com uma única predição por modelo |

**Recursos e restrições:**
- O scikit-learn 1.9.1 (a mesma versão do experimento) aceita `X_val` e `y_val` em `HistGradientBoostingClassifier.fit`. Verifiquei a assinatura: `fit(X, y, sample_weight=None, *, X_val=None, y_val=None, sample_weight_val=None)`.
- **Sorteio das trajetórias de validação:** semente fixa e independente das sementes do modelo, a mesma para as três sementes. O sorteio é registrado num manifesto próprio (`c2_manifesto.json`), com SHA-256 calculado pelo mesmo procedimento de `hash_manifesto()`.
- **O conjunto de validação do manifesto do PU não é usado** para não reaproveitar os dados que escolheram os hiperparâmetros. As 50 trajetórias por classe saem do conjunto de ajuste final (treino + validação = 500 trajetórias).
- **Proporção de dados:** é igual nos dois braços (90%), de modo que a única diferença entre controle e tratamento é a **unidade de amostragem da validação interna**. Isso evita a confusão de fatores da ablação atual do GB.

## 4. Análise pré-registrada

Esta análise é definida **antes** de qualquer execução.

1. **Por semente:** `n_iter_`, melhor iteração, curva `validation_score_`, F1 macro, MCC e acurácia balanceada nas três convenções, tempo de treino e de inferência.
2. **Controle × tratamento:**
   - diferença no F1 macro e no MCC médios das três sementes;
   - IC 95% bootstrap pareado e estratificado por classe, sobre as execuções de teste, com as mesmas reamostras (método do B4).
3. **Relato integral, qualquer que seja o resultado.** O experimento é uma **análise de sensibilidade**:
   - **não substitui** a configuração do PU;
   - **não altera** as Tabelas 6–8;
   - **não é usado para escolher** configuração alguma.
4. **Interpretação permitida:** "trocar a unidade da validação interna alterou (ou não) o ponto de parada em X iterações e o F1 macro em Y [IC]". Não se generaliza a outros conjuntos de dados nem a outros modelos.

## 5. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Nova consulta ao conjunto de teste (reuso adaptativo) | Análise pré-registrada; nenhum resultado é usado para seleção; relato como sensibilidade; limitação mantida em §4.5 |
| Validação com só 50 trajetórias por classe | Corresponde aos mesmos 10% do controle; a curva `validation_score_` é relatada |
| Variação entre sementes confundir o efeito | As três sementes são as mesmas do controle; comparação pareada por semente e na média |

## 6. Custo computacional estimado (Ryzen 7 5700X, limite de 8 threads)

| Etapa | Estimativa por semente | Base da estimativa |
|---|---|---|
| Treino até a parada (≈100–200 iterações) | 15–30 min | GB do PU: 816–896 s com parada em 118–130 iterações; GB da ablação: ≈1.200 s para 200 iterações |
| Predição no teste (10,08 M amostras) | 6–8 min | GB do PU: 383–424 s |
| Métricas e bootstrap | < 5 min | B4 |
| **Total, 3 sementes** | **≈ 1–2 h** | Se a parada ocorrer perto de 500 iterações, até ≈ 3 h |

Memória: o aumento de RSS deve ser semelhante ao do GB do PU (≈ 6,1 GiB). É compatível com 32 GB.

## 7. Implementação (após aprovação)

1. Script separado `c2_gb_validacao_por_trajetoria.py`, que lê o cache e o manifesto existentes. O `experimento_unificado.py` não é alterado.
2. Saídas em `resultados/c2/`: manifesto C2, métricas por semente, curvas de validação, custos e log.
3. Teste em modo sintético antes da execução real.
4. Inclusão no manuscrito, como análise de sensibilidade em §3.6 ou em material suplementar, só depois da execução e com a decisão dos autores.

## 8. O que não está incluído

- O C1 (curva de desempenho por número de iterações) não é viável sem retreino: os modelos da ablação não foram salvos, porque `ablacao()` não chama `joblib.dump`.
- Uma alternativa **descritiva** e sem treino seria aplicar `staged_predict` aos modelos GB do PU já salvos. Ela cobre apenas as iterações 1 a `n_iter_` (≤ 130) e não alcança 200. Ela **não foi preparada**; se for de interesse, também não pode ser usada para escolher configuração.
