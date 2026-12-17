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
