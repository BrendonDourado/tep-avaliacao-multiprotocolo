# CHANGELOG científico: revisão pré-submissão (EXP-002)

Branch: `revisao-pre-submissao`. A versão anterior está preservada no `main` e na tag `v1.0-pre-revisao` (commit `776acb1`).
**Nenhum treinamento foi executado e nenhum resultado original foi alterado.**

Legenda das referências entre colchetes: **A** = achado da auditoria (`AUDITORIA_PRE_SUBMISSAO.md`); **R** = ressalva da revisão cruzada (EXP-002, §2).

---

## 1. Manuscrito (`Manuscript_CACE_TEP_v2.docx`; o v1 foi preservado)

| # | Local | Antes | Depois | Justificativa |
|---|---|---|---|---|
| M1 | Resumo | "ablations reproduced both inversions by limiting tree depth and by disabling early stopping"; "majority voting over whole runs" | "…by limiting Random Forest depth and by replacing early stopping with 200 fixed iterations"; "majority voting per run (seed 42)" | A14, R-ablação: o tratamento não é só "desligar a parada antecipada". O voto é da semente 42. Resumo com 248 palavras. |
| M2 | §1, parágrafo de abordagem | "through independent replication" | "by comparing independently implemented protocols on a shared dataset and test set" | R-reuso do teste: evitar afirmar independência experimental. |
| M3 | §1, contribuições | 4 itens | Abre com a contribuição metodológica (a sensibilidade do benchmark às escolhas experimentais) e acrescenta o item das ablações | Pedido de fortalecer a originalidade sem exagero. Nenhum resultado novo. |
| M4 | §1, objetivo; §2.2 (título); §3.2; §4.1 H5; §4.5; §5 | "independent protocols" | "independently implemented protocols" | R-reuso do teste. |
| M5 | Tabela 2 | coluna "duplicated" | "duplicate keys", com nota atribuindo a auditoria a P2/P3 e pendência B3 | A11: o código do PU não verificava duplicatas. |
| M6 | §2.2, PU | "SHA-256-verified manifest" | "the split manifest is recorded with a SHA-256 fingerprint" | A10: o hash não era verificado. |
| M7 | §2.2, PU | (ausente) | Exceção explícita: validação interna do early stopping do GB por amostras; GB ajustado com 90% das amostras | A02, R-early stopping. |
| M8 | §2.2, PU | "time-stamped execution log … on 9 November" | O log registra horas; a data vem do registro de data dos arquivos | A16-D7. |
| M9 | §2.2, ablações | "combines these two decisions" | Três mudanças simultâneas: parada antecipada, iterações (118–130 → 200) e fração de dados (90% → 100%); avaliadas no teste | A14, R-ablação. |
| M10 | Tabela 3 | "8 for all models"; treino final do PU | "limit of 8 (decision tree single-threaded)"; "GB: 90% of samples" | A17.3, A02. |
| M11 | §2.3 | (ausente) | `n_iter_` = 118–130 (melhor 98–110); "this effect was not measured"; distribuição de classes (450 mil normal; 240 mil por falha, pendente de B3); pesos de classe da RL e do SVM; convergência do SVM (30 épocas) e da RL (60 iterações) | A02, A15, R-distribuição de classes. Sem afirmação de direção do viés. |
| M12 | Tabela 4 | SVM do PU "up to 200 epochs"; XGB sem subsampling; GB de P1 sem profundidade; GB do PU sem detalhe | "up to 50 epochs (stopped after 30)"; "row and column subsampling 0.8" (P1 e PU); "depth 6" (P1); "early stopping on a random 10% of training samples…; stopped after 118–130" | A13, A15, A16-D4/D5/D6. |
| M13 | §2.4 | — | Acurácia = acurácia balanceada no pós-falha (teste balanceado) | A04. |
| M14 | §2.4, item PU | ICs da semente 42 | Testes de Friedman/Wilcoxon com a semente 42; IC bootstrap da média das 3 sementes, com as mesmas reamostras para todos (B4); IC condicionado aos modelos treinados | A06, pedido B4. |
| M15 | §2.4, final | "all models used eight threads, and peak resident memory was measured" | Limite de 8 threads; memória = aumento máximo do RSS em relação à base (≈3,5 GiB de dados), amostrado a cada 50 ms, não é o pico absoluto; tempos medidos uma vez | A07, A17.2, A17.3. |
| M16 | Tabela 6 e nota | ICs da semente 42 junto das médias | Médias (± dp) de 3 sementes e marcador [CI B4]; nota reescrita | A06; aguarda B4. |
| M17 | §3.2 | "0.014 [0.013, 0.014]" | acrescido "(seed 42)" | A06. |
| M18 | §3.4 e Tabela 8 | "153 MB to 5.25 GB"; "Size (MB)"; "Peak training memory (GB)"; "highest peak memory, 7.3 GB … 5.25 GB file" | "153.5 MB (P1) to 5,251 MiB (PU)"; P3 e PU em MiB, P1/P2 "as reported"; "RSS increase in training (GiB)"; "7.3 GiB … 5.13 GiB file"; nota da tabela reescrita | A07, A08, A16-D2. |
| M19 | §3.5 | Voto sem regra de desempate; "difference of up to 0.014" | Semente 42, desempate para a classe 0, pendências B1; "0.015" | A05, A16-D1. |
| M20 | §3.6 | "Disabling early stopping … (a single treatment combining the two decisions)" | "Replacing early stopping with 200 fixed iterations"; três mudanças; sem atribuição causal; modelos da ablação não salvos, então a curva por iteração não pode ser reconstruída sem retreino | A14, R-ablação. |
| M21 | Tabela 9 | Rótulos do GB | "(early stopping: 118–130 iterations; 90% of samples)" / "(200 iterations; all samples)" | A14. |
| M22 | §4.1 H3, H4, H5 | "training memory (2.3 GB)"; árvore só de P3; "two configuration choices" | "resident memory grew … (2.3 GiB)"; árvore do PU com profundidade 107 e 82.274 folhas; ablação do GB como tratamento composto | A07, A17.5, A14. |
| M23 | §4.5 | — | Bordas da grade (XGB, GB, RF); reuso adaptativo do teste pelas ablações; variabilidade de tempo (até ≈30%); novos itens "Internal validation of early stopping" e "Code version" | A03, A13, A17.1, A17.2, R-reuso do teste. |
| M24 | §5 | "three independent protocols"; ablação do GB | "independently implemented"; exceção da validação interna do GB; semente 42 no voto; ablação como tratamento composto | A14, R. |
| M25 | Data availability | hash `091129ecf5aab406…` (errado) | hash completo `8fa78e20…3bb67` e procedimento; SHA-256 dos .RData (B2); scripts de figuras e verificações; versão do código não arquivada; repositório de P3; P1/P2 pendente de decisão | A10, A13, decisão 1.6. |

**Números alterados:** apenas D1 (0,014 → 0,015), o tamanho do arquivo do RF (5,25 GB → 5,13 GiB) e o hash. Nenhum outro valor de resultado mudou.

**Origem do hash errado (novo achado desta etapa):** o hash `091129ecf5aab406…` citado na v1 é o que o modo sintético de teste (`--sintetico --rapido`) gera de forma determinística. Ele foi transcrito de uma execução de teste, e não do experimento.

## 2. Highlights (`Highlights_v2.docx`)

| Antes | Depois | Justificativa |
|---|---|---|
| "Ablations show two configuration choices reproduce the ranking inversions" | "Configuration changes reproduce the ranking inversions among tree ensembles" (75 caracteres) | A14: "choices" sugeria fatores isolados. |

## 3. Carta ao editor (`Cover_letter_v2.docx`)

- Novo parágrafo: o estudo trata o próprio benchmark como objeto de análise (originalidade metodológica).
- Achado 3 reescrito com a descrição correta das ablações.
- Parágrafo de dados: o código de um dos protocolos independentes também é público; as limitações, inclusive o teste compartilhado, estão declaradas.

## 4. Código (`experimento_unificado.py`)

| Alteração | Linhas (v2) | Efeito nos resultados | Justificativa |
|---|---|---|---|
| Aviso no cabeçalho: a versão executada não foi arquivada; este arquivo não é o original | docstring | nenhum | Pedido 5; A13 |
| `hash_manifesto()`: procedimento único, com chaves de classe convertidas para int | nova função | nenhum (gera o mesmo hash) | A10 |
| `mascaras_treino()` verifica o hash do manifesto e recusa um arquivo alterado | início da função | nenhum | A10 |
| `metadados_cache.json` e `verificar_cache()`: recusa cache `--rapido`/`--sintetico` numa execução completa; aceita cache legado só com o número completo de linhas | novas funções | nenhum | A12 |
| SVM `max_iter` 200 → 50, com comentário | `construir()` | nenhum (convergiu em 30 épocas) | A13; valor lido nos modelos salvos |
| Docstrings: `PicoMemoria` mede aumento de RSS em MiB; `tamanho_mb` está em MiB | comentários | nenhum | A07, A08 |

**Testes realizados:**
- Sintaxe verificada.
- Com dados sintéticos, a etapa `dados` gera o mesmo hash da versão anterior (`091129ecf5aab406`) e reaproveita o cache compatível.
- Um cache incompatível é recusado com mensagem clara.
- O manifesto real confere com `hash_manifesto()`.

## 5. Dependências (`requirements.txt`)

- Fixadas as versões registradas em `ambiente.json`: numpy 2.4.6, pandas 3.0.3, scikit-learn 1.9.1, xgboost 3.4.1.
- scipy, pyreadr, psutil, joblib e matplotlib ficaram **sem** versão fixada, porque as versões usadas não foram registradas. Fixar uma versão seria declarar algo que não se pode comprovar.

## 6. README

Reescrito com:
- aviso de branch e tag;
- seção "Versão do código", com as diferenças conhecidas e a declaração de que a versão executada não foi arquivada;
- procedimento do hash e esclarecimento sobre o hash sintético;
- unidades (MiB; aumento de RSS);
- reprodução, incluindo as figuras e os scripts B;
- status do código de P1/P2;
- link de P3.

## 7. Novos arquivos

| Caminho | Conteúdo |
|---|---|
| `auditoria_pre_submissao/comum.py`, `b1_…`, `b2_…`, `b3_…`, `b4_….py` | Scripts B1–B4 (só leitura dos resultados; saída em `resultados/auditoria_pre_submissao/`) |
| `figuras_manuscrito/gerar_figuras_manuscrito.py` | Figuras 1–4 do manuscrito, lendo os CSV do PU |
| `figuras_manuscrito/valores_protocolos_individuais.csv` | Valores de P1–P3 usados nas figuras, com a fonte de cada número |
| `docs/revisao_pre_submissao/` | Auditoria, este changelog, relatório de correções e proposta C2 |

**Testes:** B1–B4 foram executados num cenário sintético gerado pelo próprio `experimento_unificado.py`:
- B1 reproduz exatamente `voto_majoritario.csv` (diferença ≤ 1e-16);
- B4 reproduz as médias de `metricas_por_semente.csv` (diferença ≤ 6e-17);
- B2 confere o hash;
- B3 detecta vetores repetidos entre partições, que existem no cenário sintético porque o gerador usa a mesma semente nas duas partições;
- as figuras geradas pelo novo script coincidem com as do manuscrito (diferença < 0,1% dos pixels, vinda de valores do PU agora não arredondados).

---

# EXP-003: validação final e manuscrito v3 (17/12/2026)

Base: resultados reais de B1–B4 executados pelo autor em 17/12/2026 (log `resultados/auditoria_pre_submissao/log_auditoria.txt`) e revisão cruzada do v2 feita com o ChatGPT. Sem novo treinamento. Nenhum resultado original foi alterado. O v2 foi preservado.

## 8. Manuscrito (`Manuscript_CACE_TEP_v3.docx` / `.pdf`; 31 páginas; resumo com 249 palavras)

| # | Seção | Mudança | Origem |
|---|---|---|---|
| V1 | Resumo | Restringe a afirmação sobre a literatura aos 13 estudos examinados (4 declaram divisão por execução; 3 a convenção pré-falha). | Item 5 |
| V2 | Resumo | Informa que o gradient boosting do PU foi ajustado com 90% das amostras. | Item 5 |
| V3 | Resumo | Ablações: profundidade do RF reproduz a inversão nas três sementes; a troca do early stopping por 200 iterações rebaixa o GB e o deixa abaixo da árvore em uma de três sementes. | Itens 3, 9 |
| V4 | Resumo | Voto: RF supera o XGB nas três sementes (diferença 0,021; IC 95% 0,018–0,023), em vez de "semente 42". | B1 |
| V5 | Tabela 2, nota | Resultado de B3: nenhuma chave duplicada; vetores idênticos (310.801 linhas no treino, 1.807.705 no teste) dentro da execução e entre condições, nunca entre execuções da mesma condição; nenhum vetor comum a treino e teste; origem não investigada. | B3, item 8 |
| V6 | 2.2 | "não depende dessas escolhas" → "é robusto às configurações examinadas, o que não mostra independência de toda escolha de protocolo". | Item 4 |
| V7 | Introdução | "mostra quais resultados se repetem apesar dessas escolhas" → "quais são robustos a essas escolhas"; contribuição (iii) reescrita. | Item 4 |
| V8 | 2.3 | Distribuição 450.000/240.000 confirmada nos dados gravados (marcador B3 removido). | B3 |
| V9 | 2.4 | Marcador B4 substituído pela descrição do bootstrap pareado das diferenças. | B4 |
| V10 | Tabela 6 | IC 95% do F1 macro do PU (média das sementes) nas seis linhas. | B4 |
| V11 | 3.2 | Menor vantagem do XGB sobre o GB: 0,015 [0,014; 0,015] na média das sementes (antes 0,014, semente 42); faixa entre XGB, GB e RF: 0,007 a 0,022 (antes 0,008). | B4 |
| V12 | 3.5 | Desempate corrigido: vence a classe de menor índice **entre as empatadas** (normal só quando está entre elas). Número de empates (8–20 por semente nos ensembles; 28–37 na árvore), sensibilidade (≤ 0,002), médias de três sementes e IC da diferença RF − XGB. | Item 1, B1 |
| V13 | 3.6 | A ablação do GB reproduziu a inversão com a árvore só na semente 42 (0,752 < 0,765); média 0,774 acima da árvore. Conclusão da seção reescrita. | Item 3 |
| V14 | 4.1 (H5) | Mesma qualificação; o RF supera o XGB por execução "nas três sementes". | Itens 3, 9 |
| V15 | 4.2 | Lyu et al.: "excluem as três falhas por semelhança com a operação normal" → "deixam as três falhas fora do benchmark" (o motivo não foi verificado). | Item 10 |
| V16 | Introdução e 4.3 | Lyu et al.: retirado o valor "até 23 pontos" e a atribuição causal (mudança de distribuição + janelas sobrepostas), que não puderam ser conferidos no texto acessível; mantida a fragilidade em base independente, que consta do resumo do trabalho. | Item 10 |
| V17 | 4.5 | "Protocolos não fatoriais": a ablação do RF mudou um fator; a do GB mudou três ao mesmo tempo e não os isolou. | Item 2 |
| V18 | 4.5 | "Versão do código": a equivalência não pode ser verificada por completo; as diferenças identificadas estão documentadas; os resultados foram conferidos contra os artefatos gravados. | Item 6 |
| V19 | 5 | Conclusões alinhadas com V3, V4 e V13. Trabalho futuro (i): "acrescentam cerca de dez pontos na literatura" (sem fonte) → resultado de Koçak et al. (2026) com janelas temporais (F1 macro por execução 0,95). | Itens 9, 10 |
| V20 | Disponibilidade de dados | B2: cópias conferidas contra os SHA-256 do repositório. P1/P2: "o código não está publicado" (sem "disponível sob solicitação"). Versão do script: "não preservada". | Itens 6, 8, 12 |
| V21 | Declaração de IA | Acrescentado o ChatGPT (OpenAI), usado na revisão crítica simulada do manuscrito e dos relatórios de auditoria. | Item 7 |
| V22 | Financiamento | Conferido: a frase segue a Portaria CAPES nº 206/2018 ("This study was financed in part by … – Finance Code 001"). Sem mudança. | Item 7 |
| V23 | Referências | Alviz-Meza, Khan e Lyu com todos os autores (Crossref); Alviz-Meza com fascículo 8 (11); Avanashilingam com volume 5 (1). Demais 24 com DOI conferidos sem divergência. | Item 10 |

## 9. Highlights (`Highlights_v3.docx`)

- Highlight 5: "Configuration changes reproduce the ranking inversions among tree ensembles" → "Limiting Random Forest depth reproduced its ranking inversion with the tree" (75 caracteres).

## 10. Carta ao editor (`Cover_letter_v3.docx`)

- Afirmação sobre a literatura restrita aos treze estudos examinados.
- 90% das amostras para o gradient boosting.
- Achados: RF supera o XGB por execução nas três sementes; ablação do GB qualificada (uma de três sementes).
- Código de P1/P2 declarado como não publicado.
- Data "[date]" → "December 2026" (ajustar no dia do envio, se desejado).

## 11. README e resultados

- README: tabela com os SHA-256 de B2, parágrafo de equivalência entre versões, resumo de B1–B4.
- `resultados/auditoria_pre_submissao/`: saídas reais de B1–B4 e log (arquivos novos; nenhum original alterado).

## 12. Complemento EXP-003 (revisão cruzada de B1–B4)

| # | Onde | Mudança |
|---|---|---|
| V24 | 3.2 | Separadas as duas análises do PU: testes de postos (Friedman, Wilcoxon–Holm, rank-biserial) com as predições da semente 42; bootstrap pareado com as médias das três sementes. Todas as 15 diferenças da média das sementes excluem o zero em F1 macro e em MCC. Menor vantagem do XGB (sobre o GB): 0,015 [0,014; 0,015] em F1 macro e em MCC. |
| V25 | Tabela 6 | IC 95% do MCC do PU (B4) nas seis linhas; DP do MCC do GB (0,002), antes omitido; larguras das colunas ajustadas. |
| V26 | 4.1 (H5a) e 5 | Diferença do voto RF − XGB com IC (0,021; IC 95% 0,018–0,023). Os valores conferem com os da revisão cruzada (RF 0,882628; XGB 0,861762; diferença 0,020867 [0,018219; 0,023483]; 1.000/1.000 reamostras a favor do RF). |
| V27 | Highlight 1 | "Six classical classifiers compared on the TEP under four run-level protocols" → "XGBoost led sample-level rankings; Random Forest led run-level voting in all seeds" (82 caracteres). |
| V28 | Carta | IC da diferença do voto. |
| V29 | Código | Novo `auditoria_pre_submissao/b3_1_repeticoes.py` (só leitura; testado em cenário sintético com sementes compartilhadas). Nenhum arquivo original alterado. |
| V30 | Documentação | Novo `B3_1_ANALISE_REPETICOES.md`: método, critérios de interpretação definidos antes da execução, comandos. **Resultados reais pendentes: o script precisa ser executado no computador do autor.** |

O manuscrito passou a 32 páginas. A nota da Tabela 2 ("origin not investigated") será revista depois da execução do B3.1.

## 13. Complemento EXP-003 (inspeção estática do B3.1)

| # | Onde | Mudança |
|---|---|---|
| V31 | `b3_1_repeticoes.py`, item 9 | **Erro corrigido.** As predições gravadas têm 10.080.000 linhas (teste inteiro); a versão anterior as comparava com as 8.400.000 pós-falha e ignorava o modelo, deixando apenas um aviso. Agora aplica a máscara pós-falha e interrompe a execução diante de qualquer outro tamanho. |
| V32 | `b3_1_repeticoes.py`, item 9 | Conferência obrigatória: as métricas com todas as linhas têm de reproduzir `metricas_por_semente.csv` (≤ 1e‑9), e o voto, `b1_voto_por_semente.csv`; caso contrário, a execução para. |
| V33 | `b3_1_repeticoes.py`, item 9b | Bootstrap alternativo agrupado por simulationRun (21 condições juntas; B = 1000; semente 2026) para os IC de B1 e B4, com os IC originais lado a lado. Análise de sensibilidade; os IC originais não são alterados. |
| V34 | `B3_1_ANALISE_REPETICOES.md` | Retirada a afirmação de que descartar o trecho pré-falha elimina a dependência entre trajetórias; critérios de decisão para o bootstrap agrupado. |
| V35 | Manuscrito, 3.6 | "reproduced the P1 and P3 inversion" → "reproduced the inversion observed in P3 (gradient boosting below the tree) …; in P1, which also used 200 fixed iterations, gradient boosting had ranked second". No P1 o GB ficou em 2º lugar; a inversão GB < árvore só ocorreu no P3. |

## 14. Resultados reais do B3.1 (17/12/2026)

Executado pelo autor (log 17:56–17:57). Conferências aprovadas: métricas originais reproduzidas (diferença máxima de 5,6e‑17) e voto do B1 reproduzido (diferença 0). Saídas `b3_1_*` acrescentadas a `resultados/auditoria_pre_submissao/`; os arquivos de B1–B4 recebidos de novo são idênticos aos já gravados.

| # | Onde | Mudança |
|---|---|---|
| V36 | Tabela 2, nota | "Their origin was not investigated" → origem identificada: sementes do simulador partilhadas por `simulationRun` entre condições; idênticas antes da falha em 100% das 500 execuções; nas falhas 8–13, 16–18 e 20, também nas primeiras amostras pós-início (mediana de 3 a 41); 1,0% do teste pós-falha com rótulo conflitante; igualdade avaliada bit a bit em precisão simples. |
| V37 | 2.1 | "500 independent runs" → execuções independentes dentro da condição, mas não entre condições com o mesmo `simulationRun`; "an independent trajectory" → "a trajectory". |
| V38 | 2.4 | Remissão à análise de sensibilidade do bootstrap agrupado. |
| V39 | 4.5 | Nova ameaça "Shared simulator seeds": sobreposição treino/validação (498/500 valores de `simulationRun`; 5,8% da validação idêntica a linhas de treino; efeito na seleção não medido); teste externo sem vetores em comum; o descarte do pré-falha não elimina necessariamente a dependência; bootstrap agrupado (limites mudam ≤ 0,0002 em B4 e ≤ 0,0004 no voto; todas as diferenças continuam excluindo o zero); exclusão das linhas conflitantes (+0,002 a +0,004 no F1 macro, ordem inalterada). |
| V40 | 4.2 | As repetições não explicam o bloco normal–3–9–15 (falhas 3 e 15 divergem na primeira amostra; só 0,7% da falha 9 coincide). |
| V41 | 5 | Limitações: dados simulados com sementes partilhadas entre condições. |
| V42 | README, `B3_1_ANALISE_REPETICOES.md` | Resultados reais preenchidos; desfecho dos critérios pré-definidos. |

Manuscrito com 33 páginas. Resumo, highlights e carta sem mudança (as conclusões não mudaram).

---

# EXP-004: finalização para submissão (17/12/2026)

Base: revisão cruzada do B3.1 e do manuscrito feita com o ChatGPT. Sem novo treinamento e sem novos resultados: todos os números vêm das saídas já gravadas de B1–B4 e B3.1.

## 15. Manuscrito v4 (`Manuscript_CACE_TEP_v4.docx` / `.pdf`; 33 páginas; resumo com 249 palavras)

| # | Onde | Mudança |
|---|---|---|
| W1 | 2.2 | Explicitado que a divisão por execução não torna independentes execuções de condições diferentes com o mesmo `simulationRun`. |
| W2 | Introdução | "500 independent runs per condition" → "500 runs per condition generated with different random seeds". |
| W3 | 4.5 | Retirado "slightly": "hyperparameter selection may therefore have been optimistic, to an extent that was not measured". |
| W4 | 4.5 | Nova ameaça "Statistical tests and dependence between conditions": Friedman, Wilcoxon–Holm e bootstrap por execução não consideram a dependência entre condições; o bootstrap agrupado vale **só para o PU** e não valida os testes de postos nem as análises de P1, P2 e P3. |
| W5 | 4.5 | Faixa da exclusão das amostras conflitantes: +0,0020 a +0,0045 (antes, "0.002 to 0.004"). |
| W6 | 4.5 e nota da Tabela 2 | Igualdade verificada em float32 e não refeita em float64. Amostras conflitantes inseparáveis "por qualquer classificador que use apenas as 52 variáveis instantâneas" (antes, sem restrição). |
| W7 | 5 | Recomendação: em futuras divisões de treino e validação, colocar na mesma partição todas as execuções que compartilham um `simulationRun`. |
| W8 | 2.4, 4.5, Disponibilidade de dados | Remissões ao Material Suplementar S2. |
| W9 | Declaração de IA | Inclui os scripts de auditoria (Claude) e a revisão crítica dos scripts (ChatGPT); os scripts de auditoria foram executados pelos autores. Formato conferido com o Guide for Authors atual. |
| W10 | Rodapé | Numeração de página duplicada corrigida: o número da página recebia também a numeração de linhas (`suppressLineNumbers`). |

## 16. Material suplementar (`Supplementary_Material.docx` + `S2_data/`)

- **S1 traduzido para o inglês.** O conteúdo é o do `S1_trabalhos_tabela1.md`.
- **S2 novo:**
  - método de igualdade (float32, bit a bit, hashes BLAKE2b, SHA-256 das tabelas de grupos);
  - origem das repetições (Tabela S2.1);
  - sensibilidade à exclusão das amostras conflitantes (Tabela S2.2);
  - IC estratificados e agrupados dos modelos (S2.3), das 15 diferenças pareadas em F1 macro e MCC (S2.4) e do voto RF − XGB por semente (S2.5).
- Os CSV com precisão completa são gerados por `material_suplementar/build_s2_data.py`; o DOCX, por `build_sup.py`.

## 17. Repositório

- `README.md` em inglês, com conteúdo, dados e hashes, versão do código, reprodução, auditorias, limitações conhecidas, situação de P1/P2/P3 e licença (ainda não escolhida). A versão em português foi mantida em `README.pt.md`.
- Ficam fora do repositório, pelo `.gitignore`, o cache, as predições, os modelos e os `.RData`.

## 18. Highlights e carta

- Highlights: sem mudança de conteúdo (5 itens, 58–82 caracteres); arquivo renomeado para `Highlights.docx`.
- Carta: data retirada (a data efetiva entra no dia do envio); menção às sementes compartilhadas identificadas na auditoria (S2).

---

# EXP-005: preparação operacional da submissão (17/12/2026)

Sem novo treinamento e sem mudança de resultados.

| # | Onde | Mudança |
|---|---|---|
| X1 | Histórico a publicar | Branch `publicacao-v1.0.0`, reescrito a partir do `main`. Tira do histórico novo um caminho pessoal do Windows, um caminho local de exemplo nos comentários do B3.1 e as linhas `Claude-Session` das mensagens de commit; mantém o `Co-Authored-By` (uso de IA declarado). O branch privado `revisao-pre-submissao` foi preservado sem mudança. |
| X2 | `artigo/` | Retirada da versão pública atual (a cópia privada foi preservada fora do repositório). Continua no histórico já público do `main`. |
| X3 | `LICENSE`, `CITATION.cff`, `.zenodo.json` | MIT só para o código escrito pelos autores. Os dados de Rieth et al., o P3 e o texto do manuscrito não são relicenciados. Metadados de citação e do Zenodo. Tudo depende da aprovação dos autores. |
| X4 | `figuras_manuscrito/` | Opção `--formatos` (png, pdf, eps, tiff). PDF vetorial com fontes embutidas e TIFF RGB a 600 dpi com LZW. Os PNG regerados são idênticos pixel a pixel aos do manuscrito. Saídas em `figuras_manuscrito/saida/`. |
| X5 | Manuscrito, 2.4 e legenda da Fig. 1 | Política de imagens da Elsevier: as Figs. 2–4 são visualizações de dados, então ferramenta, versão e desenvolvedor são informados nos Métodos. A Fig. 1 é ilustrativa, então a ferramenta e o uso são informados na legenda. A declaração de IA também cita o código das figuras. |
| X6 | Introdução e S1 | Khan et al. (2026): o texto publicado descreve 21 modos de falha e não identifica a versão da base; o uso da base de Rieth não pôde ser confirmado. A avaliação dos critérios da Tabela 1 não muda. |
