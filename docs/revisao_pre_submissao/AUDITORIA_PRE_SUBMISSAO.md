# EXP-001: Auditoria científica e computacional pré-submissão

**Artigo:** *Predictive performance and computational cost of classical machine learning for fault diagnosis in the Tennessee Eastman process: a multi-protocol evaluation*
**Revista-alvo:** Computers & Chemical Engineering (Elsevier)
**Data da auditoria:** 17/12/2026
**Restrições respeitadas:** nenhum código ou manuscrito foi alterado, nenhum treinamento foi executado e todos os resultados foram preservados. Os modelos salvos foram apenas **lidos**, para extrair atributos de convergência.

---

## 0. Escopo, versões auditadas e acesso

### 0.1 Versões auditadas

| Item | Versão / identificação |
|---|---|
| Manuscrito | `Submissao_CACE/Manuscript_CACE_TEP.docx` de 17/12/2026, 28 páginas (SHA-256 `3b5822beb6ed6b4f…`). As páginas citadas abaixo são as do PDF gerado desse arquivo. |
| Código do PU | `experimento_unificado.py`, 522 linhas (SHA-256 `675442c0f2419e5a…`). A cópia no PC e a do GitHub (commit `776acb1`) são idênticas. |
| Resultados do PU | `resultados/` no PC e no GitHub: CSV, JSON, `log.txt` e 16 modelos `.joblib` |
| Protocolo P3 | Repositório público `ricardoarfr/MEI0028-modelagem-e-simulacao`, commit `3a329cb` (código, tabelas e metadados) |
| Protocolos P1 e P2 | Apenas os artigos individuais em PDF (`WPIA-Desempenho_preditivo.pdf` e `artigo_wp1a_sodebras….pdf`) |

### 0.2 Arquivos aos quais NÃO tive acesso

| Arquivo | Consequência |
|---|---|
| **Parecer simulado do ChatGPT** | Não recebi o texto do parecer. Auditei os 17 pontos listados na solicitação. Não consigo dizer quais apontamentos do parecer não constam dessa lista. |
| **Código-fonte de P1** (Brendon) | Não está na pasta `Base de dados` nem no GitHub. Os números de P1 foram conferidos só contra o artigo individual. A implementação de métricas, estatística e auditoria de P1 **não foi verificada**. |
| **Código-fonte de P2** (André) | Mesma situação de P1. |
| **Versão exata do script que gerou o PU principal** | O script atual foi modificado em 11/11/2026 15:38, depois da execução principal (9–10/11). A versão executada não foi arquivada (ver A13). |
| `cache/train.npz` e `cache/test.npz` e os `.RData` com falhas (≈1,3 GB) | São grandes demais para transferir. A checagem de duplicatas e o hash dos dados de entrada não puderam ser refeitos aqui (ver A11). |
| `RF_s42.joblib` (5,5 GB) e `XGB_s*.joblib` | Não foram inspecionados. Seus atributos não são necessários para os achados. |
| Pasta `teste_rapido/` | Não foi inspecionada. O log mostra que ela não contaminou `resultados/` (ver A12). |

### 0.3 Evidências produzidas nesta auditoria (sem treinamento)

- Leitura dos modelos salvos `GB_s{42,123,2024}`, `SVM_s{42,123,2024}`, `RL_s42` e `AD_s42` com scikit-learn 1.9.1, a mesma versão do experimento.
- Comparação da implementação própria de F1 macro e MCC (`f1_mcc_de_cm`) com o scikit-learn em 200 casos sintéticos.
- Recálculo, a partir dos CSV/JSON, de todos os números do PU citados no manuscrito.
- Conferência dos números de P3 contra `results/tables/*.csv` do repositório de P3, e dos de P1 e P2 contra os PDFs individuais.

---

## 1. Resumo executivo

**Nenhum dos achados exige novo treinamento para tornar o artigo defensável.** Não há vazamento de dados entre treino, validação e teste. As métricas e os testes estatísticos estão implementados corretamente, e os números das tabelas conferem com os resultados brutos. Os problemas encontrados são, em sua maioria, de **descrição e de documentação**. Alguns deles, porém, um revisor atento encontraria:

- o hash SHA-256 citado no artigo está errado;
- a "memória de pico" é, na verdade, um incremento;
- as unidades MB/GB são, na verdade, MiB/GiB;
- o SVM executado tinha `max_iter=50`, e não 200;
- a ablação do gradient boosting não é "desligar a parada antecipada", e sim **acrescentar de 70 a 82 iterações**.

| # | Ponto | Classificação | Prioridade | Retreino? |
|---|---|---|---|---|
| A01 | Vazamento treino/validação/teste | Problema inexistente | – | Não |
| A02 | Validação interna do early stopping | Limitação reconhecida + erro de descrição (menor) | Alta (texto) | Não |
| A03 | Reutilização do teste nos 4 protocolos | Limitação reconhecida | Média (texto) | Não |
| A04 | Implementação de F1 macro, MCC e acurácia balanceada | Problema inexistente | – | Não |
| A05 | Testes estatísticos e bootstrap | Problema inexistente (implementação); melhoria no voto majoritário | Média | Não |
| A06 | Médias de sementes × IC da semente 42 | Limitação já sinalizada; melhoria opcional | Média | Não |
| A07 | Medição de memória | **Erro confirmado** | **Alta** | Não |
| A08 | Unidades MB/MiB/GB/GiB | **Erro confirmado** | **Alta** | Não |
| A09 | Figuras, múltiplas sementes e `pivot()` | Problema inexistente; melhoria de reprodutibilidade | Baixa | Não |
| A10 | Hash SHA-256 | **Erro confirmado** (dois problemas) | **Alta** | Não |
| A11 | Auditoria de duplicados | **Erro confirmado** (atribuição) | Média | Não |
| A12 | Reutilização de cache | Problema inexistente nos resultados; melhoria no código | Baixa | Não |
| A13 | Reprodutibilidade de P1, P2, P3 e PU | **Erro confirmado** (código executado ≠ publicado) + limitação | **Alta** | Não |
| A14 | Ablação do gradient boosting | Limitação reconhecida, com **interpretação a corrigir** | **Alta** | Não (experimento opcional) |
| A15 | Configuração, convergência e equidade do SVM | Erro confirmado (Tabela 4) + limitação | Alta (texto) | Não |
| A16 | Correspondência de números | 7 divergências, todas menores | Alta (texto) | Não |
| A17 | Outros problemas | 5 itens (grade de busca, tempos, voto, threads, data no log) | Média | Não |

---

## 2. Achados detalhados

### A01. Vazamento de dados entre treinamento, validação e teste

**Classificação:** Problema inexistente.

**Descrição.** Verifiquei se alguma execução (trajetória) ou amostra aparece em mais de um conjunto, se algum pré-processamento foi ajustado com dados de validação ou teste e se o teste influenciou alguma escolha.

**Evidência.**
- O treino e o teste vêm de **arquivos distintos do Rieth et al.**, gerados com sementes diferentes, de modo que a independência entre eles é estrutural.
- A divisão treino/validação é por execução e por classe, com semente 42 (`preparar_dados`, linhas 148–161). O `assert` na linha 157 impede sobreposição.
  - Reverifiquei o manifesto: 400/100 execuções por classe, sem interseção.
- As máscaras de treino e validação também têm `assert` (linhas 174–182).
- A padronização está dentro do `Pipeline` (linhas 189–192), então só vê dados de ajuste.
- A busca usa apenas o treino (subamostrado com `s % 5 == 0`) e a validação (linhas 243–247). O teste não é carregado em `busca()`.
- O treino final usa treino + validação (linha 274), procedimento padrão depois do congelamento.
- O piloto de vazamento usa só a partição de treino (linhas 418–444).
- O log mostra o congelamento às 21:40:18 e o primeiro modelo treinado às 21:42:01 (linhas 34–36 do log). `estatistica()` rodou uma única vez (linha 63 do log).

**Arquivo/linha:** `experimento_unificado.py` 148–161, 174–182, 243–247, 271–276, 418–444.
**Artigo:** p. 5–6, §2.1–2.2.
**Impacto:** nenhum.
**Solução:** nenhuma.
**Retreino:** não.
**Prioridade:** –.

---

### A02. Validação interna do early stopping do HistGradientBoosting por amostras individuais

**Classificação:** Limitação metodológica reconhecida, com um **erro de descrição menor**.

**Descrição.** Com `early_stopping=True, validation_fraction=0.1` (linhas 198–201), o scikit-learn separa 10% das **amostras** do conjunto de ajuste de forma aleatória e estratificada, e não por execução. Como amostras vizinhas de uma mesma execução são quase idênticas, a perda nesse conjunto interno é otimista: o critério tende a parar *mais tarde* do que pararia com uma separação por execução. Isso **não** envolve o conjunto de teste.

**Evidência nova** (lida dos modelos salvos, sem retreino):

| Semente | `n_iter_` | Melhor iteração (perda de validação) | `max_iter` |
|---|---|---|---|
| 42 | 127 | 107 | 500 |
| 123 | 130 | 110 | 500 |
| 2024 | 118 | 98 | 500 |

- O critério nunca chegou perto do limite de 500 iterações. O scikit-learn mantém as 20 iterações após o melhor ponto (`n_iter_no_change=20`), sem retroceder.
- Os modelos GB finais foram ajustados com **90% de 5,25 M amostras** (≈4,73 M), e não com 5,25 M como o texto dá a entender para todos os modelos.

**Arquivo/linha:** `experimento_unificado.py` 198–201.
**Artigo:**
- p. 8, §2.3: já declara a separação por amostras;
- p. 6, §2.2, e Tabela 3 (p. 7): "final training on training plus validation (5.25 million samples)" vale para todos os modelos, exceto o GB.

**Impacto científico:** baixo. O sentido do viés é conhecido (parada tardia), e a ablação (A14) mostra que mais iterações *pioram* o GB. Com uma validação por execução, o GB provavelmente pararia ainda antes, de modo que o resultado atual não favorece o GB artificialmente. A posição do GB (2º lugar, 0,008 acima do RF) pode ser sensível a isso; isso não foi testado.

**Solução proposta (texto):**
1. Informar `n_iter_` de 118–130 e a melhor iteração de 98–110 em §2.3 ou na Tabela 4.
2. Informar que o GB final foi ajustado com 90% dos dados.
3. Manter a limitação em §4.5.

**Retreino:** não. Um experimento opcional com validação interna por execução está descrito em C2.
**Prioridade:** alta (texto, custo zero).

---

### A03. Reutilização da base de teste nos quatro protocolos

**Classificação:** Limitação metodológica reconhecida.

**Descrição.** P1, P2, P3 e PU avaliam no mesmo arquivo de teste do Rieth et al. O PU foi desenhado **depois** de se conhecerem os resultados de teste de P1–P3, e as duas ablações foram motivadas por inversões observadas no teste e também são avaliadas no teste (`ablacao()`, linha 454). Há, portanto, reutilização adaptativa do teste.

**Evidência.**
- `ablacao()` usa `carregar("test")` (linha 454).
- O manuscrito já declara a limitação (p. 22, §4.5, "Shared test set and posterior protocol") e trata as ablações como análises explicativas (p. 6, §2.2).
- **Não há sinal de sobreajuste ao teste.** A validação do PU (busca, por execução) e o teste ficam próximos para todos os modelos:

| Modelo | F1 macro na validação (busca) | F1 macro no teste (semente 42) |
|---|---|---|
| XGB | 0,8204 | 0,8237 |
| GB | 0,7997 | 0,8098 |
| RF | 0,7907 | 0,8019 |
| AD | 0,7486 | 0,7651 |
| SVM | 0,4698 | 0,4649 |
| RL | 0,4543 | 0,4517 |

Os valores de validação são **um pouco menores** que os de teste para as árvores, porque a busca usou 1/5 das amostras de treino. A ordem dos modelos é a mesma.

**Artigo:** p. 22, §4.5; p. 6, §2.2.
**Impacto científico:** moderado em tese, baixo na prática. As conclusões principais (H1, a superioridade das árvores, o bloco 0–3–9–15 e o efeito de convenção) não dependem de decisões adaptativas.

**Solução proposta (texto):**
1. Acrescentar a §4.5 a concordância entre validação e teste mostrada acima, como evidência de ausência de sobreajuste ao teste.
2. Deixar explícito que as ablações foram avaliadas no teste.

**Retreino:** não.
**Prioridade:** média.

---

### A04. Implementação de F1 macro, MCC e acurácia balanceada

**Classificação:** Problema inexistente.

**Evidência.**
- `metricas()` (linhas 236–239) usa `f1_score(average="macro", labels=range(21), zero_division=0)`, `matthews_corrcoef` (multiclasse de Gorodkin) e `balanced_accuracy_score` (média das revocações), todos do scikit-learn.
- A implementação própria usada no bootstrap, `f1_mcc_de_cm` (linhas 313–319), **coincide exatamente** com o scikit-learn: a diferença máxima foi 0 em 200 casos sintéticos, inclusive com uma classe nunca prevista.
- No PU, os valores de `bootstrap_ic.csv` coincidem com `metricas_por_semente.csv` da semente 42 (diferença 0).
- Na convenção pós-falha, a acurácia e a acurácia balanceada são **idênticas** em todos os casos, porque o teste fica exatamente balanceado (800 amostras × 500 execuções por classe). Isso é correto, mas convém dizer no texto para evitar estranhamento.

**Arquivo/linha:** 236–239, 313–319.
**Impacto:** nenhum.
**Solução:** opcional, uma frase em §2.4 sobre acurácia = acurácia balanceada no pós-falha.
**Retreino:** não.

---

### A05. Testes estatísticos, bootstrap e intervalos de confiança

**Classificação:** Problema inexistente na implementação do PU; melhoria recomendada no voto majoritário; P1 e P2 não verificáveis.

**Evidência (PU).**
- **Friedman:** `scipy.stats.friedmanchisquare` sobre a acurácia por execução (10.500 × 6). W de Kendall = χ²/(N(k−1)) (linha 360). Os rankings usam `rankdata(-A)`, com 1 = melhor. Está correto.
- **Wilcoxon:** pareado, `zero_method="wilcox"`. A correlação rank-biserial pareada é (R⁺ − R⁻)/ΣR sobre as diferenças não nulas (linha 366). Está correto.
- **Holm:** a implementação (linhas 306–310) está correta, com monotonicidade e limite em 1.
- **Bootstrap:**
  - por execução, estratificado por classe, com B = 1000 e IC percentil;
  - as matrizes de confusão são agregadas por execução e reamostradas por contagem (linhas 376–388), o que está correto e é eficiente;
  - as diferenças entre pares usam as mesmas reamostras, ou seja, são pareadas;
  - o valor `dif_f1` reportado é a média das diferenças bootstrap, e não a diferença pontual; a discrepância é desprezível.
- **Piloto:** o IC é calculado por t sobre 10 repetições (linhas 441–443). Está correto.

**P3:** Friedman e Wilcoxon–Holm conferem com `tab07_estatistica.csv` (χ² = 23,86 e 23,51; p mínimo 0,0625).

**P1 e P2:** sem acesso ao código. Os valores do manuscrito conferem com os PDFs individuais.

**Melhoria recomendada: voto majoritário.**
- `voto_majoritario.csv` usa só a **semente 42** e **não tem IC** (linhas 403–409).
- Em caso de empate, `argmax` favorece a menor classe, ou seja, a classe normal (0).
- A inversão RF > XGB (0,882 × 0,862) aparece no **resumo**, nos destaques e na conclusão. Um revisor pode pedir a incerteza.

**Artigo:** p. 12–13, §3.2; p. 17, §3.5; resumo.
**Impacto:** baixo (implementação); médio (voto sem IC numa afirmação de destaque).

**Solução proposta:** cálculo B1, sem treino (ver plano):
1. calcular o IC bootstrap por execução da diferença RF − XGB no F1 por execução;
2. repetir o voto para as sementes 123 e 2024 a partir das predições já salvas;
3. contar os empates.

**Retreino:** não.
**Custo:** minutos, no PC.
**Prioridade:** média-alta.

---

### A06. Separação entre médias de sementes e intervalos de confiança da semente 42

**Classificação:** Limitação já sinalizada no texto; melhoria opcional.

**Descrição.** Na Tabela 6 (p. 12), o valor central do PU é a média de 3 sementes e o IC vem da semente 42. A nota da tabela já explica isso. Porém:

| GB | F1 macro |
|---|---|
| Semente 42 | 0,8098 |
| Semente 123 | 0,8069 |
| Semente 2024 | 0,8102 |
| Média | 0,8089 |
| IC 95% (semente 42) | [0,8090; 0,8105] |

Com 4 casas, **a média fica fora do IC** que a acompanha. Com 3 casas ("0,809 [0,809; 0,811]") a diferença não aparece, mas o leitor pode estranhar.

**Arquivo/linha:** 350–356 (semente de referência = `SEEDS[0]`) e 379.
**Artigo:** Tabela 6, p. 12; §2.4, p. 10.
**Impacto:** baixo. É uma questão de apresentação, e a nota está correta.

**Solução proposta (escolher uma):**
- **(a), custo zero:** na Tabela 6, mostrar o valor da semente 42 ao lado do seu IC e deixar média ± dp em outra coluna; ou
- **(b), cálculo B4 sem treino:** calcular o IC bootstrap do **F1 médio das três sementes**, reamostrando as execuções e aplicando-as às três predições.

**Retreino:** não.
**Prioridade:** média.

---

### A07. Medição de memória: pico absoluto ou incremento

**Classificação:** **Erro confirmado** (descrição incorreta da grandeza).

**Descrição.** A classe `PicoMemoria` (linhas 221–233) registra `(pico − base)`, em que `base` é o RSS do processo **antes** do `fit`. A grandeza é, portanto, o **incremento máximo de RSS** durante o ajuste, e não o pico absoluto. A base já contém os dados carregados. Estimativa pelos tamanhos dos arrays:

| Componente | Tamanho |
|---|---|
| `Xtr` (5,25 M × 52 × float32) | 1,02 GiB |
| `te["X"]` (10,08 M × 52 × float32) | 1,95 GiB |
| Vetores int64 do teste (f, r, s, y_fis, y_exec, run) | 0,45 GiB |
| **Total, mais o interpretador e as bibliotecas** | **≈3,5 GiB** |

O pico absoluto do RF seria, então, da ordem de 7,3 + 3,5 ≈ 11 GiB.

**Outras fragilidades da medição:**
- **Amostragem:** o RSS é lido a cada 50 ms (linha 228), então picos curtos podem escapar.
- **Sistema:** no Windows, o RSS do `psutil` é o *working set*.
- **Reuso de memória:** os modelos foram treinados em sequência no mesmo processo. O alocador pode reter memória do modelo anterior, e isso *subestima* o incremento dos seguintes.
- **Inferência:** o incremento na inferência foi medido, mas não é reportado. Para o RF ele chega a 8,3–14,5 GiB.
- **P3:** mediu outra grandeza, o `ru_maxrss` absoluto do subprocesso (`src/07_treino_final.py`, linhas 50–52). As definições diferem entre protocolos. O manuscrito só reporta a do PU.

**Artigo:**
- p. 10, §2.4: "peak resident memory was measured during training and inference";
- p. 16, Tabela 8: coluna "Peak training memory PU (GB)";
- p. 15–16, §3.4: "highest peak memory, 7.3 GB";
- p. 21, §4.1, H3: "more training memory (2.3 GB) than the tree (0.2 GB)".

**Impacto científico:** moderado na descrição, baixo nas conclusões. A ordem relativa (RF > GB > XGB ≈ RL/SVM > AD) é plausível e não muda.

**Solução proposta (texto):**
1. Renomear para "maximum increase in resident memory during training (GiB), relative to the process memory before fitting, sampled every 50 ms".
2. Informar que a base inclui ≈3,5 GiB de dados carregados.
3. Mencionar a limitação da medição sequencial.
4. Nenhuma tabela precisa ser recalculada.

**Retreino:** não.
**Prioridade:** **alta**, porque é fácil de um revisor notar ao ler o código.

---

### A08. Unidades MB, MiB, GB e GiB

**Classificação:** **Erro confirmado.**

**Evidência.**
- **Código:** `tamanho_mb = bytes / 2**20` (linha 291) e `PicoMemoria.mb = … / 2**20` (linha 233). As grandezas estão em **MiB**, mas o rótulo diz MB.
- **Conferência com bytes:** o tamanho de `RF_s42.joblib` no PC é 5.508.602.625 bytes, o que dá:
  - 5.253,4 MiB, que é o valor registrado em `custos.csv`;
  - **5,13 GiB**;
  - 5,51 GB (decimal).
- **Manuscrito:**
  - p. 15–16 diz "5.25 GB file", o que está **errado** em qualquer convenção;
  - a Tabela 8 (p. 16) traz "Size … (MB)" com valores em MiB e "Peak training memory (GB)" com valores em GiB (7.483 MiB / 1024 = 7,31).
- **P3:** também usa 2²⁰ (`src/08_avaliacao.py`, linha 98). Seus valores na Tabela 8 estão em MiB: 300.141.484 B = 286,2 MiB.
- **P1 e P2:** a base não é verificável sem o código. P2 escreve "1.769,66 MB" e "1,77 GB", e P1 escreve "6,4 KB" e "7,56 MB".

**Artigo:** Tabela 8, p. 16; §3.4, p. 15–16; §4.1, p. 21.
**Impacto:** baixo nas conclusões e alto na credibilidade, por ser um erro objetivo.

**Solução proposta:**
1. Na Tabela 8, usar "MiB" e "GiB" nas colunas do PU e do P3.
2. Para P1 e P2, acrescentar a nota "units as reported in the original studies".
3. No texto, trocar "5.25 GB file" por "5.13 GiB (5,251 MiB)".

**Retreino:** não.
**Prioridade:** **alta.**

---

### A09. Geração de figuras, múltiplas sementes e `pivot()`

**Classificação:** Problema inexistente (para os resultados publicados); melhoria de reprodutibilidade.

**Evidência.**
- `figuras()` (linhas 481–499) faz `pivot(index="classe", columns="modelo")` sobre `metricas_por_classe.csv`. Esse arquivo **já está agregado** por (modelo, classe) via `groupby(...).mean()` (linhas 345–346), então não há duplicatas. Se houvesse, o pandas levantaria `ValueError`, e o erro não passaria em silêncio.
- O gráfico de Pareto de `figuras()` usa médias por modelo. Está correto.
- **As figuras do manuscrito não são geradas por `figuras()`.** Elas vêm de um script separado (`figs_en.py`, no ambiente de trabalho, fora do repositório), e:
  - as Figuras 2 e 4 usam **valores transcritos à mão** das Tabelas 6 e 8; conferi um a um, e todos coincidem;
  - a Figura 3 lê `matriz_confusao_XGB.csv` (semente 42, como diz a legenda);
  - a Figura 1 é um esquema.

**Artigo:** Figuras 1–4, p. 6, 13, 14 e 17.
**Impacto:** nenhum nos números; a reprodutibilidade das figuras fica fraca.

**Solução proposta:** publicar no repositório o script das figuras do manuscrito, lendo os CSV do PU e uma tabela CSV com os valores de P1–P3 extraídos dos artigos individuais.

**Retreino:** não.
**Prioridade:** baixa.

---

### A10. Geração e validação dos hashes SHA-256

**Classificação:** **Erro confirmado** (dois problemas).

**Problema 1. O hash citado no manuscrito está errado.**
- A seção *Data availability* (p. 25) cita `091129ecf5aab406…`.
- O manifesto, o log (linha 8) e o recálculo dão `8fa78e209c2fc800…`.
- O valor errado não vem de nenhum arquivo do PU. É erro de transcrição, introduzido na redação.

**Problema 2. O manifesto é chamado de "SHA-256-verified" (p. 6, §2.2), mas o hash nunca é verificado.**
- O hash é calculado em `preparar_dados` (linhas 158–159) sobre `json.dumps(man, sort_keys=True)`, com **chaves inteiras** (0, 1, …, 20).
- Ao ser salvo e relido, o JSON passa a ter **chaves texto** ("0", "1", "10", …), e `sort_keys` as ordena de outra forma. Por isso:
  - o recálculo ingênuo a partir do arquivo dá `b5417a9b…`, que **não confere**;
  - só confere convertendo as chaves de volta para inteiro, o que reproduz `8fa78e20…`.
- `mascaras_treino` (linhas 174–182) lê o manifesto sem checar o hash.
- Não há hash dos **arquivos de entrada** (.RData). O P3 tem MD5 dos downloads.

**Artigo:** p. 6, §2.2 ("SHA-256-verified manifest"); p. 25, *Data availability*.
**Impacto:** baixo no científico e **alto na credibilidade**, porque um revisor que tente conferir o hash vai falhar.

**Solução proposta:**
1. Corrigir o hash no texto para `8fa78e209c2fc800…`.
2. Trocar "SHA-256-verified" por "with a SHA-256 fingerprint", ou publicar o script de verificação B2.
3. Documentar o procedimento no README: chaves convertidas para int e `sort_keys=True`.
4. Opcional (B2): registrar o SHA-256 dos 4 arquivos .RData.

**Retreino:** não.
**Prioridade:** **alta.**

---

### A11. Auditoria de registros duplicados

**Classificação:** **Erro confirmado** (atribuição da evidência). A checagem de vetores duplicados é uma suspeita que exige investigação.

**Evidência.**
- A auditoria do PU (linhas 138–145) registra linhas, ausentes, infinitos e execuções por classe, **mas não verifica duplicatas**. `auditoria_*.json` não tem esse campo.
- A Tabela 2 (p. 5) tem a coluna "Missing, infinite, duplicated = 0". Essa informação vem dos protocolos individuais:
  - **P3** verifica duplicatas de **chave** (faultNumber, simulationRun, sample): `src/02_auditoria.py`, linha 21, resultado 0 nos quatro arquivos (`reports/01-auditoria.md`);
  - **P2** declara "repetições da chave" = 0 (PDF, §II.1);
  - **P1** declara "registros duplicados" = 0 (PDF, §2.2), mas o método não é verificável.
- Nenhum protocolo acessível verificou duplicatas do **vetor de 52 variáveis**. Não pude verificar aqui (A0.2).

**Artigo:** Tabela 2, p. 5; §2.1, p. 5.
**Impacto:** baixo.

**Solução proposta:**
1. Rotular a coluna como "duplicate keys (faultNumber, simulationRun, sample)" e atribuir a auditoria a P2/P3.
2. Opcional (B3): rodar no PC uma checagem de duplicatas de chave e de vetor no cache do PU.

**Retreino:** não.
**Custo:** minutos.
**Prioridade:** média.

---

### A12. Reutilização de resultados em cache

**Classificação:** Problema inexistente nos resultados publicados; melhoria no código.

**Riscos no código:**
- `preparar_dados` pula a leitura se `cache/test.npz` existir (linha 118), **sem registrar** se o cache veio de uma execução `--rapido`.
- `busca`, `final` e `ablacao` retomam a partir de arquivos existentes (linhas 251–258, 284–285 e 456–458).

**Evidência de que nada disso afetou os resultados:**
- O log mostra leitura **nova** dos .RData às 19:32, com 5.250.000 e 10.080.000 linhas, ou seja, sem cache reduzido.
- `busca_hiperparametros.csv` tem 21 linhas e coincide valor a valor com o log, sem linhas espúrias.
- `custos.csv` tem 18 linhas únicas (6 modelos × 3 sementes), sem duplicatas.
- As predições foram geradas em uma única sessão (log, linhas 35–53), e a estatística foi executada uma vez.
- Na ablação, as retomadas estão registradas ("já existe", log linhas 92–104) e os valores conferem.
- A sessão foi interrompida entre 20:44 e 21:30 durante a busca. Não há evidência de mudança de código nesse intervalo, mas também não há como provar que não houve (ver A13).

**Solução proposta (código, após aprovação):** gravar no cache os metadados (`--rapido`, número de execuções, hash dos .RData) e recusar cache incompatível.

**Retreino:** não.
**Prioridade:** baixa.

---

### A13. Reprodutibilidade de P1, P2, P3 e PU

**Classificação:** **Erro confirmado** (o código executado é diferente do publicado) + limitação.

**Evidência.**
- **O SVM executado tinha `max_iter=50`.** Os três modelos `SVM_s*.joblib` salvos têm `max_iter=50`. O código publicado (linha 191) e a Tabela 4 (p. 9: "up to 200 epochs") dizem 200.
  - Em todas as sementes, `n_iter_ = 30`: o SGD parou pelo critério de tolerância antes dos dois limites.
  - **O resultado seria idêntico com 200.** O impacto é só documental.
- **O script atual foi modificado em 11/11/2026 15:38,** depois da execução principal (configurações congeladas em 09/11 21:40; estatística em 10/11 07:19). A alteração acrescentou `ablacao()`.
  - A versão anterior disponível (enviada no início do projeto) difere em quatro pontos: grade do RF, `max_iter` do SVM, escrita de `custos.csv` e definição de `pos_falha`.
  - Conferi que a definição de `pos_falha` antiga é **logicamente equivalente** à atual.
  - A grade do RF executada (folhas 20/50) é a do código atual, segundo o log.
  - **Conclusão:** a versão exata executada não foi arquivada, mas as diferenças identificadas não alteram resultados.
- **Dependências sem versão:** `requirements.txt` não fixa versões. As versões usadas estão só em `ambiente.json`.
- **Origem das figuras:** os scripts das figuras do manuscrito não estão no repositório (A09).
- **P1 e P2:** o código não está publicado nem acessível. O manuscrito só cita o repositório do PU.
- **P3:** o repositório é público e completo (código, tabelas e metadados), mas **não é citado** no manuscrito.

**Artigo:** Tabela 4, p. 9; *Data availability*, p. 25.
**Impacto científico:** moderado. A C&CE e os revisores valorizam a reprodutibilidade, e a declaração de dados promete mais do que o repositório entrega para P1 e P2.

**Solução proposta:**
1. Corrigir a Tabela 4 para "SGD hinge; α = 10⁻⁵; balanced classes; max. 50 epochs (converged after 30)".
2. Alinhar o código publicado a `max_iter=50`, com um comentário.
3. Fixar as versões em `requirements.txt`, conforme `ambiente.json`.
4. Citar o repositório de P3 em *Data availability*.
5. Para P1 e P2, publicar o código ou declarar "available from the corresponding author on request".
6. Registrar no README a cronologia das execuções.

**Retreino:** não.
**Prioridade:** **alta** (texto), média (código).

---

### A14. Ablação do gradient boosting (parada antecipada e número de iterações alterados juntos)

**Classificação:** Limitação reconhecida, com **interpretação a corrigir**.

**Descrição.** A variante `GB_sem_parada_antecipada` (linhas 465–467) muda três coisas ao mesmo tempo:
1. desliga a parada antecipada;
2. fixa 200 iterações;
3. treina com 100% dos dados, contra 90% no PU.

O manuscrito já a descreve como "tratamento conjunto" (p. 6, §2.2; p. 18, §3.6).

**Evidência nova (A02).** Os modelos com parada antecipada usaram **118–130 iterações**. A ablação, portanto, **acrescenta de 70 a 82 iterações**, e o tempo de inferência confirma isso:

| Variante | Inferência (µs/amostra) |
|---|---|
| GB do PU | 40,4 |
| GB da ablação | 76,7 |

A queda de F1 (0,809 → 0,774) e o aumento da variância entre sementes (dp 0,002 → 0,020) são, mais provavelmente, efeito de **iterações a mais** (sobreajuste), e não da "ausência de parada antecipada" em si.

**Hipótese, não verificada:** sem parada antecipada e sem subamostragem, o único uso de `random_state` no HistGradientBoosting é a subamostra de 200 mil pontos para definir as faixas dos histogramas. A variação entre sementes viria, então, desse sorteio.

**Afirmações a corrigir:**
- Resumo (p. 1): "reproduced both inversions … by disabling early stopping".
- Destaques e carta ao editor: "two configuration choices".
- §4.1, H5 (p. 21) e §5 (p. 23): "early stopping disabled with 200 fixed iterations".

**Impacto científico:** moderado. A conclusão qualitativa (a configuração do GB basta para reproduzir a instabilidade de P3) se mantém, mas o mecanismo descrito no resumo é impreciso.

**Solução proposta (texto, custo zero):** reescrever como "replacing early stopping, which selected 118–130 iterations, with 200 fixed iterations". Em §3.6, informar `n_iter_` e dizer que o efeito é compatível com sobreajuste por excesso de iterações.

**Experimento opcional C1**, que **decompõe** o efeito sem novo desenho experimental:
- treinar o GB sem parada antecipada com 200 iterações (1 vez por semente);
- avaliar com `staged_predict` nas iterações 100, 120, 130, 150 e 200, o que dá a curva F1 × iterações.
- **Custo estimado:** 3 sementes × (≈20 min de treino + ≈10–15 min de predição em estágios no teste) ≈ **1,5–2 h** no Ryzen 7 5700X.
- Não é necessário para a submissão.

**Retreino:** não obrigatório.
**Prioridade:** **alta** (texto), baixa (C1).

---

### A15. Configuração, convergência e equidade da comparação do SVM

**Classificação:** Erro confirmado (Tabela 4, ver A13) + limitação reconhecida.

**Evidência.**
- **Configuração:** SVM linear por SGD (hinge), `average=True`, `class_weight="balanced"`, α = 10⁻⁵ escolhido entre {10⁻⁶, 10⁻⁵, 10⁻⁴}, `max_iter=50` na execução.
- **Convergência:** `n_iter_ = 30` em todas as sementes, então convergiu pelo critério `tol=1e-4` com `n_iter_no_change=5`.
- **RL:** `n_iter_ = 60` de 1000, então convergiu (com `tol=1e-3`, relativamente frouxo).
- **Equidade:**
  - o SVM linear e a RL são lineares nos 52 atributos instantâneos. A comparação com as árvores mede, portanto, *modelo linear × não linear*, como o texto já reconhece (H1, p. 20);
  - a grade do SVM é pequena (3 valores);
  - a RL não usa `class_weight`, enquanto o SVM usa `balanced`. É uma assimetria menor: as classes do treino do PU são quase balanceadas (normal ≈ 450 mil × ≈ 480 mil por falha).
- **Rótulo nas tabelas:** a linha "SVM" mistura o SVM linear (P1, P2, PU) com o Nyström (P3), mas o texto explica isso.

**Artigo:** Tabela 4, p. 9; §2.3, p. 8–9; §4.1, p. 20.
**Impacto:** baixo. Nenhum ajuste plausível de um modelo linear fecharia uma diferença de 0,30 de F1 macro.

**Solução proposta:**
1. Corrigir a Tabela 4 (A13).
2. Informar a convergência (30 épocas; RL em 60 iterações).
3. Citar a assimetria de `class_weight`.

**Retreino:** não.
**Prioridade:** alta (Tabela 4), baixa (o restante).

---

### A16. Correspondência entre resultados originais e o manuscrito

**Método.**
- **PU:** recalculei todos os números a partir de `metricas_por_semente.csv`, `metricas_por_classe.csv`, `bootstrap_*.csv`, `friedman.json`, `wilcoxon_holm.csv`, `voto_majoritario.csv`, `custos.csv`, `ablacao.csv`, `piloto_resumo.csv` e `matriz_confusao_XGB.csv`.
- **P3:** conferi contra `results/tables/*.csv`.
- **P1 e P2:** conferi contra os PDFs individuais.

**Conferem** (arredondamento a 3 casas):
- **Tabela 6, PU:** F1 macro, MCC e IC 95% dos seis modelos.
- **Tabela 6, P1:** 0,800/0,793/0,757/0,765/0,478/0,472 e os MCC.
- **Tabela 6, P2:** todos os valores.
- **Tabela 6, P3:** médias e desvios.
- **Tabela 5:** PU (log/`piloto_resumo`) e P3 (`tab_piloto_vazamento_resumo`).
- **Tabela 7:** P1, P3 e PU.
- **Tabela 8:** tempos de inferência dos 4 protocolos; tamanhos; picos (como incremento, ver A07).
- **Tabela 9:** RF prof. 30, de 0,758 (diferenças pareadas −0,0437 a −0,0442) e MCC 0,768; GB 0,752/0,783/0,788; inferências 9,08 e 76,68 µs.
- **Estatística do PU:** Friedman χ² = 21.154,87, W = 0,403; ranks 1,78/2,78/3,04; XGB − GB = 0,014 [0,013; 0,014]; rank-biserial 0,77.
- **Estatística de P1 e P3:** Friedman, W e rank-biserial (0,351; 0,098; 0,93–0,95).
- **Voto majoritário:** P3 e PU.
- **Rótulo da execução:** P3 e PU (XGB 0,824 / 0,826 / 0,738).
- **Matrizes de confusão:** percentuais de P2, P3 e PU.
- **Tempos de treino:** P1, P2, P3 e PU.
- **Razões de custo:** 15×, 49×, 194× e 149×; faixa de 89–96%; margem mínima de 0,19.
- **Sokolov:** 0,660 e 0,432.

**Divergências encontradas:**

| # | Local | Manuscrito | Correto | Gravidade |
|---|---|---|---|---|
| D1 | §3.5, p. 18 | "post-fault and physical … difference of up to 0.014" | **0,015** (RL: 0,4665 − 0,4517 = 0,0148) | Menor |
| D2 | §3.4, p. 15–16 | "5.25 GB file" | 5,13 GiB / 5.251 MiB (A08) | Menor, mas objetiva |
| D3 | *Data availability*, p. 25 | SHA-256 `091129ecf5aab406…` | `8fa78e209c2fc800…` (A10) | **Alta** (verificável) |
| D4 | Tabela 4, p. 9 | SVM do PU "up to 200 epochs" | máx. 50 épocas; convergiu em 30 (A13) | Média |
| D5 | Tabela 4, p. 9 | XGB do PU e de P1 sem `subsample` e `colsample_bytree` | ambos = 0,8 (código, linha 206; PDF de P1) | Média (configuração incompleta) |
| D6 | Tabela 4, p. 9 | GB de P1 "η = 0.05; 200 iterations; 31 leaves" | mais "profundidade = 6" (PDF de P1) | Menor |
| D7 | §2.2, p. 6 | "the log records the freezing … at 21:40 on 9 November 2026" | o log só tem **horas**. A data vem das datas dos arquivos (`config_congelada.json`: 09/11/2026 21:40) | Menor |
| D8 | Tabela 5, p. 11 | P3, árvore sem poda: IC [0,025; 0,029] | limite superior 0,0295 (0,030 arredondando para cima) | Desprezível |

**Solução:** corrigir D1–D7 no texto. D8 é opcional.
**Retreino:** não.
**Prioridade:** alta para D3–D5; média para as demais.

---

### A17. Outros problemas científicos ou computacionais

**A17.1. Melhores configurações na borda da grade de busca.**
- **Classificação:** limitação não declarada.
- **Evidência:**
  - o XGB escolheu a maior configuração (500 árvores, profundidade 8);
  - o GB escolheu 63 folhas (o maior valor);
  - o RF escolheu folha 20, o menor valor da grade, porque a folha 5 foi excluída por memória (comentário na linha 213).
- **Consequência:** esses modelos podem estar subajustados na grade. Isso afeta mais o RF e diz respeito justamente às afirmações sobre a ordem RF/GB/XGB (H5a/H5b).
- **Solução:** declarar em §4.5. Uma busca ampliada **não é recomendada** (o RF leva ≈1,5 h por ajuste).
- **Prioridade:** média.

**A17.2. Tempos de inferência medidos uma única vez, sem aquecimento.**
- **Classificação:** limitação não declarada.
- **Evidência:** modelos de estrutura idêntica variaram de 62 a 90 µs por amostra (GB da ablação), e o RF variou de 11,3 a 15,3 µs entre sementes. A primeira execução é a mais lenta.
- **Consequência:** a ordem de grandeza e as razões entre modelos ficam preservadas, mas a precisão das duas casas decimais na Tabela 8 é ilusória.
- **Solução:** declarar a variabilidade de ±20–30% em §2.4 ou §4.5.
- **Prioridade:** média.

**A17.3. "8 threads for all models".**
- **Classificação:** erro menor de descrição.
- **Evidência:** a árvore de decisão do scikit-learn é sequencial, e o limite de 8 threads (linhas 43–44) não a torna paralela. A RL com L-BFGS só paraleliza o que o BLAS paraleliza.
- **Artigo:** Tabela 3 (p. 7) e §2.4 (p. 10).
- **Solução:** trocar por "thread limit set to 8 for all models; the decision tree is single-threaded".
- **Prioridade:** média.

**A17.4. Voto majoritário.**
- Ver A05: só a semente 42, sem IC, com desempate a favor da classe 0.
- **Prioridade:** média-alta, porque está no resumo.

**A17.5. Profundidade da árvore do PU.**
- **Classificação:** melhoria opcional.
- **Evidência:** `AD_s42` tem profundidade 107 e 82.274 folhas. O texto (H4, p. 21) cita só a árvore de P3 (profundidade 82, cerca de 18 mil folhas).
- **Solução:** acrescentar o dado do PU, que reforça o argumento de baixa interpretabilidade.
- **Prioridade:** baixa.

---

## 3. Plano mínimo de correções

**Princípio:** nenhum experimento novo é necessário para tornar o artigo defensável. O plano tem três blocos. **Os blocos A e B bastam para a submissão.**

### Bloco A. Correções de texto (sem computação). Obrigatório.

| Item | Correção | Achado |
|---|---|---|
| A-1 | Corrigir o hash para `8fa78e209c2fc800…`; trocar "SHA-256-verified" por "with a SHA-256 fingerprint" e documentar o procedimento | A10 |
| A-2 | Memória: renomear para "maximum RSS increase during training (GiB)", informar a base de ≈3,5 GiB e a amostragem de 50 ms | A07 |
| A-3 | Unidades: MiB/GiB nas colunas do PU e de P3; nota para P1 e P2; trocar "5.25 GB" por "5.13 GiB" | A08 |
| A-4 | Tabela 4: SVM com máx. 50 épocas (convergiu em 30); `subsample`/`colsample` 0,8 no XGB (P1 e PU); profundidade 6 no GB de P1; GB do PU com 118–130 iterações e ajustado com 90% dos dados | A02, A13, A15, D4–D6 |
| A-5 | Ablação do GB: reescrever resumo, destaques, §3.6, §4.1, §5 e a carta ("200 fixed iterations instead of the 118–130 selected by early stopping") | A14 |
| A-6 | §3.5: trocar 0,014 por 0,015 | D1 |
| A-7 | §2.2: a data vem do registro de data dos arquivos, não do log | D7 |
| A-8 | Tabela 2: "duplicate keys", com a auditoria atribuída a P2 e P3 | A11 |
| A-9 | Threads: "limit of 8; decision tree single-threaded" | A17.3 |
| A-10 | *Data availability*: citar o repositório de P3; P1 e P2 com código "on request" ou publicado | A13 |
| A-11 | §4.5: acrescentar as bordas da grade (A17.1), a variabilidade de tempo (A17.2), a validação × teste como evidência contra sobreajuste ao teste (A03) e as ablações avaliadas no teste | A03, A17 |
| A-12 | Tabela 6: mostrar o valor da semente 42 ao lado do IC, ou manter a nota e acrescentar a coluna da semente 42 | A06 |

**Custo:** apenas edição. Nenhum número muda, exceto D1–D3.

### Bloco B. Cálculos sem treinamento, sobre resultados já salvos. Recomendado.

Rodam no PC do Brendon, porque os arquivos de cache e de predição estão lá. Eu preparo os scripts, e cada um leva minutos.

| Item | Cálculo | Entradas | Custo estimado |
|---|---|---|---|
| B1 | Voto majoritário: IC bootstrap por execução da diferença RF − XGB; voto das sementes 123 e 2024; contagem de empates | `predicoes/*.npy` e `cache/test.npz` | ≈5–10 min |
| B2 | SHA-256 dos 4 .RData e script de verificação do manifesto | .RData e `manifesto_divisao.json` | ≈2–5 min |
| B3 | Duplicatas de chave e do vetor de 52 variáveis no cache | `cache/*.npz` | ≈5 min |
| B4 (opcional) | IC bootstrap do F1 macro e do MCC **médios das 3 sementes** para a Tabela 6 | `predicoes/*.npy` e `cache/test.npz` | ≈15–30 min |

**Resultado esperado:** números novos só em B1, B2 e B3 (e em B4, se for feito). Nenhum resultado existente é sobrescrito: as saídas vão para arquivos novos (`resultados/auditoria_*`).

### Bloco C. Experimentos opcionais (não necessários para a submissão)

| Item | Experimento | Por quê | Custo estimado |
|---|---|---|---|
| C1 | GB sem parada antecipada, 200 iterações, com `staged_predict` em 100–200 (3 sementes) | Separa "número de iterações" de "parada antecipada" na ablação | ≈1,5–2 h (Ryzen 7 5700X) |
| C2 | GB com parada antecipada usando validação **por execução** (iterações escolhidas na validação do manifesto) | Mede o efeito do viés de A02 | ≈1,5 h |

**Não recomendados** (caros e fora do escopo da submissão):
- ampliar a grade do RF (folha 5 exige ≈20 GB por modelo);
- refazer P1 e P2;
- validar externamente no conjunto de Reinartz et al. (2021). Este fica como trabalho futuro, já citado em §5.

### Mudanças de código (após aprovação, sem afetar resultados)

1. `max_iter=50` no SVM, com comentário, para refletir a execução.
2. Fixar versões em `requirements.txt`.
3. Função de verificação do hash, com chaves convertidas para int.
4. Metadados no cache, com recusa de cache `--rapido`.
5. Publicar o script das figuras do manuscrito e o README com a cronologia.

---

## 4. Decisões que preciso de você antes de implementar

1. **Aprovar os blocos A e B.** No bloco B, você roda os scripts no seu PC, porque não tenho terminal na sua máquina.
2. **Bloco C:** executar C1 (≈2 h) ou ficar só com a correção de texto da ablação?
3. **Tabela 6 (A06):** opção (a), sem custo, ou (b), cálculo B4?
4. **Código de P1 e P2:** publicar no GitHub ou declarar "disponível sob solicitação"? O código de P1 é seu; o de P2 depende do André.
5. **Parecer do ChatGPT:** se quiser que eu confronte item a item, envie o texto. Esta auditoria cobriu os 17 pontos listados.

---

## Errata (acrescentada na etapa EXP-002, 17/12/2026)

1. **A15, distribuição das classes no treino.** O texto acima diz "normal ≈ 450 mil × ≈ 480 mil por falha". Está **errado**. Pela construção do conjunto, com rótulo físico:
   - classe normal: 500 × 500 + 20 × 500 × 20 = **450.000**;
   - cada falha: 500 × (500 − 20) = **240.000**;
   - total: 5.250.000.

   O treino é, portanto, desbalanceado: a classe normal tem ≈ 1,9 vez o tamanho de cada falha. A assimetria de pesos (RL sem `class_weight`, SVM com `balanced`) é mais relevante do que a auditoria indicou. O script B3 confere os valores no cache. Apontado pela revisão cruzada.
2. **A02, direção do viés.** A auditoria disse que a validação por amostras "tende a parar mais tarde". Essa é uma hipótese, não um resultado. O manuscrito v2 não afirma direção.
3. **A03, concordância validação × teste.** A tabela de A03 **não comprova** ausência de sobreajuste adaptativo e não foi usada no manuscrito.
4. **A14, staged_predict.** Os modelos da ablação não foram salvos (`ablacao()` não chama `joblib.dump`), então a análise por iteração sobre eles não é possível sem retreino.
5. **A10, origem do hash errado.** O hash `091129ecf5aab406…` é o que o modo sintético `--sintetico --rapido` gera de forma determinística.
