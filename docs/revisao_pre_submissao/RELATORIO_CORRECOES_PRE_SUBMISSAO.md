# EXP-002: Relatório de implementação das correções pré-submissão

**Data:** 17/12/2026
**Branch:** `revisao-pre-submissao` (local; commits a partir de `5d387a8`)
**Versão preservada:** `main` e tag `v1.0-pre-revisao` (commit `776acb1`)
**Restrições cumpridas:**
- nenhum treinamento;
- nenhum resultado original sobrescrito;
- nenhum push nem publicação remota;
- manuscrito v1 preservado.

---

## 1. Decisões aplicadas

| Decisão | Situação |
|---|---|
| Implementar o Bloco A | ✅ Manuscrito v2, highlights v2, carta v2, README. As pendências que dependem de B1–B4 ficaram marcadas em amarelo. |
| Preparar B1, B2, B3 e B4 | ✅ Scripts prontos e testados em cenário sintético. **Falta executar no seu PC.** |
| Não executar C1 | ✅ Também verifiquei que o C1 não é viável sem retreino (ver §3.4). |
| Proposta técnica de C2, sem treinar | ✅ `PROPOSTA_C2.md` |
| Recuperar e publicar o código de P1 e P2 | ⏳ Depende de vocês. O manuscrito tem um marcador para o link ou para a frase "available on request". |
| Citar o repositório de P3 | ✅ *Data availability* e README |

## 2. Ressalvas da revisão cruzada e como foram tratadas

| Ressalva | Tratamento |
|---|---|
| **Distribuição das classes.** A auditoria dizia 450 mil × 480 mil, e o correto é 450 mil × 240 mil. | **Erro meu, confirmado.** Pela construção: normal = 500×500 + 20×500×20 = 450.000; cada falha = 500×480 = 240.000. Corrigido na errata da auditoria. O manuscrito agora informa a distribuição em §2.3 (pendente de confirmação no cache por B3) e os pesos de classe (RL sem pesos, SVM com `balanced`). O cenário sintético reproduziu a fórmula (normal 18.000 e falhas 9.600 com 20 execuções por classe). |
| **Early stopping.** Não afirmar a direção do viés e explicitar a exceção à separação por trajetórias. | O manuscrito diz que o efeito "may bring the stopping point forward or delay it; this effect was not measured". A exceção aparece em §2.2, na Tabela 3, em §2.3, §4.5 e §5. Não há afirmação de que validar por trajetórias melhoraria o desempenho. |
| **Reuso adaptativo do teste.** | A concordância validação × teste **não** foi usada como evidência. Em §4.5: as ablações, motivadas por resultados de teste, foram avaliadas no mesmo teste, e o reuso adaptativo "cannot be ruled out". "Independent protocols" virou "independently implemented protocols" em todo o texto. |
| **Ablação do GB.** Três fatores simultâneos; sem atribuição causal. | Resumo, §2.2, §3.6, Tabela 9, §4.1, §5, highlights e carta descrevem as três mudanças: parada antecipada desligada, iterações de 118–130 para 200 e dados de 90% para 100%. O texto diz que a ablação não identifica qual delas causa a queda. |
| **staged_predict nos modelos da ablação.** | **Não é possível:** `ablacao()` não salva os modelos (não há `joblib.dump`). O manuscrito informa isso em §3.6. Uma análise descritiva só caberia nos modelos GB do PU, até a iteração 130, e não foi preparada (ver `PROPOSTA_C2.md`, §8). |

## 3. Bloco A: o que mudou

O detalhamento completo, linha a linha, está em `CHANGELOG_CIENTIFICO.md`. Em resumo:

### 3.1 Correções objetivas (números ou fatos errados)

| Correção | Local |
|---|---|
| Hash do manifesto: `091129…` (do teste sintético) passa a `8fa78e209c2fc800e98a5c4a9faa8d2766c25795d99a8a57ed879e13dd03bb67` | *Data availability* |
| Tamanho do RF: "5.25 GB" passa a 5.13 GiB (5.251 MiB) | §3.4 |
| "up to 0.014" passa a 0.015 | §3.5 |
| SVM do PU: "up to 200 epochs" passa a "up to 50 epochs (stopped after 30)" | Tabela 4 |
| XGBoost de P1 e do PU: acrescido "row and column subsampling 0.8" | Tabela 4 |
| GB de P1: acrescido "depth 6" | Tabela 4 |
| Data da execução: vem do registro de data dos arquivos, não do log | §2.2 |

### 3.2 Correções de descrição

- **Memória:** "peak memory" passa a "maximum increase in resident memory during fitting (GiB)", com a base de ≈3,5 GiB e a amostragem de 50 ms. Mudou em §2.4, na Tabela 8, em §3.4 e em §4.1 H3.
- **Unidades:** MiB/GiB para PU e P3; P1/P2 "as reported in the original studies".
- **Threads:** "limit of eight; decision tree single-threaded".
- **Duplicatas:** a coluna da Tabela 2 passa a "duplicate keys", com a auditoria atribuída a P2/P3.
- **Hash:** "SHA-256-verified" passa a "recorded with a SHA-256 fingerprint".
- **Intervalos:** a Tabela 6 e §2.4 descrevem o IC da média das três sementes (B4), condicionado aos modelos treinados; a média e o desvio-padrão ficam separados.

### 3.3 Acréscimos

- **§2.3:** `n_iter_` do GB, distribuição de classes, pesos de classe e convergência do SVM (30 épocas) e da RL (60 iterações).
- **§2.4:** acurácia = acurácia balanceada no pós-falha; tempos medidos uma vez.
- **§4.1 H4:** árvore do PU com profundidade 107 e 82.274 folhas.
- **§4.5:** bordas da grade; variabilidade de tempo (até ≈30%); novos itens "Internal validation of early stopping" e "Code version".
- **§1:** a contribuição é apresentada como metodológica (a sensibilidade do benchmark às escolhas experimentais), sem novos resultados.

### 3.4 Itens verificados e mantidos

Os números de P1, P2, P3 e PU nas Tabelas 5–9 e no texto já tinham sido conferidos na auditoria e não mudaram, exceto os listados em §3.1.

**Resumo:** 248 palavras. **Highlights:** 58–76 caracteres, todos ≤ 85.

## 4. Bloco B: scripts prontos, execução no seu PC

Os scripts estão em `auditoria_pre_submissao/` e também foram copiados para `Base de dados\auditoria_pre_submissao\`. Eles **só leem** os arquivos existentes e gravam em `resultados\auditoria_pre_submissao\`.

No Prompt de Comando, a partir da pasta que contém `resultados/` e os `.RData`:

```
python auditoria_pre_submissao\b2_integridade.py --dados . --resultados resultados
python auditoria_pre_submissao\b1_voto_majoritario.py --resultados resultados
python auditoria_pre_submissao\b4_ic_media_sementes.py --resultados resultados
python auditoria_pre_submissao\b3_auditoria_dados.py --resultados resultados
```

| Script | O que faz | Tempo estimado | Arquivos gerados |
|---|---|---|---|
| B2 | SHA-256 completo dos 4 .RData; verificação do hash do manifesto; consistência 400/100 com o cache | 2–5 min (leitura de ≈1,4 GB) | `b2_integridade.json` |
| B1 | Voto por execução nas 3 sementes; empates e regra de desempate; sensibilidade (empate contado como erro); IC bootstrap pareado e estratificado de RF − XGB por semente e na média; conferência com `voto_majoritario.csv` | 5–10 min | `b1_voto_por_semente.csv`, `b1_voto_resumo_modelos.csv`, `b1_diferenca_RF_XGB.csv`, `b1_resumo.json` |
| B4 | IC bootstrap do F1 macro e do MCC médios das 3 sementes (mesmas reamostras para todos); diferenças pareadas; média e dp separados; conferência com `metricas_por_semente.csv` | 10–30 min | `b4_ic_media_sementes.csv`, `b4_diferencas_media_sementes.csv`, `b4_resumo.json` |
| B3 | Duplicatas de chave; vetores idênticos (mesma execução, mesma classe, classes diferentes, treino × teste); distribuição real das classes | 10–20 min; usa ≈6–8 GB de RAM | `b3_auditoria_dados.json`, `b3_distribuicao_classes_*.csv` |

**Observações:**
- O B3 compara vetores em float32, como estão no cache. Coincidências criadas pela conversão de float64 para float32 são possíveis. A opção `--verificar-rdata` repete a checagem em float64, mas exige `pyreadr` e ≈10 GB livres.
- Todos os scripts gravam em `log_auditoria.txt`.
- **Quando terminar, me envie a pasta `resultados\auditoria_pre_submissao\`** (ou me avise, e eu a leio pelo app). Eu preencho os marcadores do manuscrito.

### Marcadores do manuscrito v2 que dependem dos scripts (em amarelo)

| Página (PDF v2) | Local | Depende de |
|---|---|---|
| p. 6 | Nota da Tabela 2 | B3 |
| p. 9 | §2.3, distribuição das classes | B3 |
| p. 11 | §2.4, item PU | B4 |
| p. 13 | Tabela 6, seis células de IC | B4 |
| p. 18 | §3.5, número de empates e IC de RF − XGB | B1 |
| p. 27 | *Data availability*, SHA-256 dos .RData | B2 |
| p. 27 | *Data availability*, código de P1/P2 | Decisão dos autores |

**Se o B1 mostrar que a vantagem do RF sobre o XGBoost no voto não se sustenta** (IC contendo zero, ou inversão em outras sementes), o resumo, §3.5, §4.1 (H5a) e §5 precisam ser reescritos. Eu farei isso sem forçar o resultado.

## 5. Reprodutibilidade

- ✅ A versão atual foi preservada (`main` + tag `v1.0-pre-revisao`), e a branch `revisao-pre-submissao` foi criada.
- ✅ Está documentado, no cabeçalho do script, no README, no manuscrito (§4.5 e *Data availability*) e neste relatório, que a versão exata executada não foi arquivada. Nada é apresentado como versão original.
- ✅ As dependências com versão comprovada foram fixadas; as demais foram deixadas sem fixação, com justificativa.
- ✅ As configurações documentadas foram corrigidas (Tabela 4; SVM `max_iter=50` no código, valor lido nos modelos).
- ✅ Os scripts das figuras foram publicados (lendo os CSV do PU; P1–P3 com fonte de cada número).
- ✅ Há verificação de integridade do manifesto e de compatibilidade do cache, testadas.
- ⚠️ **Push pendente.** O manuscrito cita arquivos que só existem nesta branch (scripts, procedimento do hash, figuras). **Antes de submeter, o conteúdo revisado precisa estar público no GitHub** (merge no `main` ou link para a branch). Aguardo sua aprovação para o push.

## 6. O que ainda está pendente

1. **Executar B1–B4 no seu PC** e me mandar as saídas. Depois disso, eu preencho os 7 locais marcados.
2. **Código de P1 e P2:** publicar, com autorização do André para o P2, ou usar "available from the corresponding author on reasonable request".
3. **Aprovar o push** da branch.
4. **Decidir sobre a C2.** Custo estimado: 1–2 h no seu PC.
5. **Versão em português** (`Artigo_CACE_TEP_portugues.docx`): **não foi atualizada** nesta etapa e corresponde ao v1. Posso atualizá-la depois que os marcadores forem preenchidos.
6. **Data da carta** ([date]): preencher no envio.

## 7. Arquivos entregues

**Na pasta `Base de dados\Submissao_CACE\`:** os arquivos v1 foram mantidos, e estes são os novos:
- `Manuscript_CACE_TEP_v2.docx` e `.pdf`;
- `Highlights_v2.docx`;
- `Cover_letter_v2.docx`;
- `Declaration_of_competing_interest_v2.docx` (texto inalterado);
- `Fig1`–`Fig4` em `figuras_v2\`.

**Na pasta `Base de dados\auditoria_pre_submissao\`:** scripts B1–B4 e `comum.py`.

**Na pasta `Base de dados\revisao_pre_submissao\`:**
- `RELATORIO_CORRECOES_PRE_SUBMISSAO.md`;
- `CHANGELOG_CIENTIFICO.md`;
- `PROPOSTA_C2.md`;
- `AUDITORIA_PRE_SUBMISSAO.md`, com a errata;
- o pacote do repositório revisado (`repositorio_revisao_pre_submissao.zip`, com a branch, para inspeção local).
