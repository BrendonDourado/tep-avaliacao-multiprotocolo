# Relatório de validação final (EXP-003)

**Artigo:** Predictive performance and computational cost of classical machine learning for fault diagnosis in the Tennessee Eastman process: a multi-protocol evaluation
**Revista-alvo:** Computers & Chemical Engineering (Elsevier)
**Data:** 17/12/2026
**Branch:** `revisao-pre-submissao` (local; **sem push**)

## 1. Resumo

O manuscrito v3 incorpora os resultados reais dos scripts B1–B4 e as 12 correções pedidas. Não sobrou nenhum marcador de edição ou resultado pendente no manuscrito, nos highlights nem na carta. As verificações foram feitas por script, e as páginas alteradas foram conferidas visualmente.

Os novos cálculos mudaram duas interpretações:

1. **A inversão RF > XGB no voto majoritário ficou mais forte.** Ela vale nas três sementes, e o IC 95% da diferença exclui o zero com folga: 0,021 [0,018; 0,023]. O RF ficou à frente em 100% das reamostras.
2. **A inversão GB < árvore na ablação ficou mais fraca.** Ela aparece só na semente 42 (0,752 < 0,765). Nas sementes 123 e 2024 o GB fica acima da árvore (0,783 e 0,788), e a média (0,774) também. O texto deixou de dizer que a ablação "reproduziu as duas inversões". Agora diz que a ablação do RF reproduz a inversão nas três sementes, e que a do GB rebaixa o modelo, aumenta a dependência da semente e o põe abaixo da árvore em uma de três sementes.

As demais conclusões (H1, H3, H4, H5c, efeitos da divisão e da convenção) continuam como estavam.

## 2. Itens do EXP-003

| # | Pedido | Situação | Onde |
|---|---|---|---|
| 1 | Desempate do voto | Corrigido: vence a classe de menor índice **entre as empatadas**. Normal só vence quando está entre elas. B1 confirma: nem todo empate virou normal (ex.: RF s2024, 15 de 20). | 3.5 |
| 2 | Ameaças: ablação do GB não isolou fatores | Corrigido. A ablação do RF mudou 1 fator; a do GB mudou 3 (early stopping, iterações, fração dos dados). | 4.5 |
| 3 | Inversão do GB em 1 de 3 sementes | Qualificado em todos os pontos: resumo, 3.6, 4.1, 5, carta e highlight 5. | — |
| 4 | Independência → robustez | 2.2 e introdução reescritas. | 1, 2.2 |
| 5 | Resumo | Exceção do GB (90%); literatura restrita aos 13 estudos examinados; 249 palavras. | Resumo |
| 6 | Equivalência de versões | "Não pode ser verificada por completo". As diferenças estão documentadas, e os resultados foram conferidos contra os artefatos gravados. | 4.5, Disponibilidade, README |
| 7 | CAPES e IA | A frase da CAPES confere com a Portaria nº 206/2018. Os bolsistas são André e Brendon, conforme você informou. A declaração de IA inclui o ChatGPT. | Financiamento, Declaração de IA |
| 8 | Marcadores B1–B4 | Todos preenchidos com os valores reais: 13 marcadores no v2, zero no v3. | Tabelas 2 e 6; seções 2.3, 2.4, 3.5; Disponibilidade |
| 9 | Atualizar interpretações | Ver a seção 1. | — |
| 10 | Referências | Ver a seção 4. | Referências, 4.2, 4.3, 5 |
| 11 | Consistência entre documentos | Ver a seção 5. | — |
| 12 | Código de P1/P2 | "Not publicly released". Não aparece "on request" em nenhum documento. | Disponibilidade, carta, README |

## 3. Valores de B1–B4 usados no v3

| Verificação | Valor no manuscrito | Fonte |
|---|---|---|
| Voto, F1 macro por execução (média ± DP de 3 sementes) | RF 0,883 ± 0,001; XGB 0,862 ± 0,001; GB 0,860 ± 0,001; AD 0,850 ± 0,001 | `b1_voto_por_semente.csv` |
| RF − XGB, por semente | 0,020 a 0,021 | `b1_diferenca_RF_XGB.csv` |
| RF − XGB, média das sementes | 0,0209 [0,0182; 0,0235], publicado como 0,021 [0,018; 0,023] | idem |
| Empates por semente | ensembles 8–20; árvore 28–37 | `b1_voto_por_semente.csv` |
| Empate como erro | variação máxima de 0,0020 (AD, s123) | idem |
| Conferência da semente 42 com `voto_majoritario.csv` | diferença 0,0 | `b1_resumo.json` |
| SHA-256 dos quatro .RData e do manifesto | conferem (8fa78e…) | `b2_integridade.json` |
| Chaves duplicadas | 0 no treino e 0 no teste | `b3_auditoria_dados.json` |
| Vetores idênticos | treino: 310.801 linhas / 37.078 grupos; teste: 1.807.705 / 123.613; entre treino e teste: 0 | idem |
| Distribuição de classes | treino final: normal 450.000, cada falha 240.000 | `b3_distribuicao_classes_train.csv` |
| IC da Tabela 6 | XGB [0,823; 0,824]; GB [0,808; 0,810]; RF [0,801; 0,803]; AD [0,764; 0,766]; SVM [0,464; 0,466]; RL [0,451; 0,453] | `b4_ic_media_sementes.csv` |
| GB − XGB | −0,0148 [−0,0151; −0,0145], publicado como vantagem de 0,015 [0,014; 0,015] | `b4_diferencas_media_sementes.csv` |
| Faixa entre XGB, GB e RF | 0,007 (RF−GB) a 0,022 (RF−XGB) | idem |

**Observação sobre B3, que não entrou no texto:** todos os grupos de vetores idênticos entre classes diferentes envolvem `faultNumber` diferentes, e nunca execuções diferentes da mesma classe. Uma hipótese é que execuções de falhas distintas com o mesmo `simulationRun` partilhem o trecho pré-falha. A contagem não fecha exatamente com essa hipótese, e ela não foi testada. O manuscrito diz apenas que a origem não foi investigada. Isso não indica vazamento, porque nenhum vetor é comum a treino e teste.

## 4. Referências

Os 27 DOI foram consultados no Crossref (o do Dataverse, no DataCite), um a um, conferindo título, autores, ano, periódico, volume, fascículo e páginas.

| Resultado | Referências |
|---|---|
| Conferem sem mudança | Breiman; Brodersen; Chen & Guestrin; Chiang 2000 e 2001; Chicco & Jurman; Cortes & Vapnik; Downs & Vogel; Friedman; Gorodkin; Hammerla & Plötz; Kapoor & Narayanan; Koçak; Leite (online em 2024; vol. 25); Li; Melo 2022 e 2024; Reinartz; Rieth (DataCite); Saeb; Sokolov; Yin 2012 e 2014 |
| Corrigidas | Alviz-Meza (5 autores; 8 (11)); Khan (9 autores); Lyu (7 autores); Avanashilingam (5 (1)) |
| Sem DOI, conferidas pelos dados bibliográficos conhecidos | Benavoli (JMLR 17(5)); Bouthillier (PMLR 97); Demšar (JMLR 7); Pedregosa (JMLR 12); Pineau (JMLR 22(164)) |

**Correspondência entre fonte e afirmação.** Conferida no texto completo ou no resumo:

- **Khan et al.:** tarefa binária, divisão 70/20/10 por execução, LR/SVM/RF como referência. Confere.
- **Koçak et al.:**
  - 0,9522 ± 0,0035 por execução, com XGBoost, em 5 sementes. Confere.
  - 6 estatísticas × 52 variáveis = 312 atributos. Confere.
- **Alviz-Meza et al.:** omissão seletiva dos cenários 3, 9 e 15. Confere.
- **Lyu et al.:**
  - 17 de 20 falhas e fragilidade em base independente. Confere pelo resumo.
  - O texto completo está atrás de verificação anti-robô no ChemRxiv e não foi contornado. Por isso o valor "até 23 pontos" e a atribuição causal foram retirados.
- **Li et al.:** usa a base original de Braatz (d00–d21), não a de Rieth. Isso não contradiz o artigo, porque Li entrou na etapa 2 (amostra por métodos, sem exigir a base de Rieth).
- **Afirmação sem fonte removida:** "temporal window features … add about ten points". Foi substituída pelo resultado de Koçak et al.

**Ponto para os autores conferirem (não altera o texto):** Khan et al. descrevem "22 operating conditions … 21 fault modes", o que não corresponde à base de Rieth (20 falhas). No S1, Khan aparece na etapa 1 (busca pelos marcadores da base de Rieth). A classificação dos critérios da Tabela 1 não muda, mas vale conferir a etapa atribuída no S1.

## 5. Consistência entre documentos

| Item | Manuscrito v3 | Highlights v3 | Carta v3 | README | S1 |
|---|---|---|---|---|---|
| Estudos examinados (4/13 e 3/13) | ✓ | — | ✓ | — | ✓ |
| Convenção: até 8,8 pontos | ✓ | ✓ | ✓ | — | — |
| Divisão por amostra: 0,013–0,056 | ✓ | ✓ | ✓ | — | — |
| Ablação do RF: 3 de 3 sementes | ✓ | ✓ | ✓ | — | — |
| Ablação do GB: 1 de 3 sementes | ✓ | — | ✓ | — | — |
| RF > XGB por execução, 3 sementes | ✓ | — | ✓ | ✓ | — |
| Código de P1/P2 não publicado | ✓ | — | ✓ | ✓ | — |
| Hash do manifesto 8fa78e… | ✓ | — | — | ✓ | — |
| SHA-256 dos .RData | citado | — | — | ✓ (tabela) | — |
| Lyu: 18 classes, sem 3, 9 e 15 | ✓ | — | — | — | ✓ |

Os highlights têm 5 itens, com 58 a 76 caracteres (limite de 85). O resumo tem 249 palavras (limite de 250). O manuscrito tem 31 páginas.

## 6. Arquivos

| Arquivo | Situação |
|---|---|
| `Manuscript_CACE_TEP_v3.docx` / `.pdf` | novo |
| `Highlights_v3.docx`, `Cover_letter_v3.docx`, `Declaration_of_competing_interest_v3.docx` | novos (a declaração só mudou de versão) |
| `docs/revisao_pre_submissao/CHANGELOG_CIENTIFICO.md` | seções 8–11 acrescentadas |
| `docs/revisao_pre_submissao/RELATORIO_VALIDACAO_FINAL.md` | este arquivo |
| `README.md` | SHA-256, equivalência entre versões e resumo de B1–B4 |
| `resultados/auditoria_pre_submissao/*` | saídas reais de B1–B4 e log (novos) |

Os arquivos v1 e v2 e os resultados originais foram preservados.

## 7. Decisões que ficam com você

1. **Push** do branch `revisao-pre-submissao` para o GitHub. Sem push, os links do artigo apontam para o README antigo do `main`, sem os scripts B, as saídas e o README novo. Recomendo fazer o push antes de submeter.
2. **Código de P1 e P2.** O texto diz que não está publicado. Se André e você decidirem publicar, basta trocar a frase pelo link.
3. **C2** (proposta de reexecução do GB com validação por execução): não foi executada, e o artigo não depende dela.
4. **Versão em português** do artigo: continua no v1. Pode ser atualizada se for útil para a banca ou o orientador.
5. **Data da carta:** "December 2026". Ajuste no dia do envio, se quiser.
6. **Khan et al. no S1:** conferir a etapa de busca (seção 4).

## 8. Complemento: revisão cruzada de B1–B4 e B3.1

- **Item 1 do complemento:** os valores do voto já estavam incorporados e conferem com os da revisão cruzada (0,882628; 0,861762; 0,020867 [0,018219; 0,023483]). Foram acrescentados:
  - o IC do MCC na Tabela 6;
  - a separação explícita entre os testes da semente 42 e o bootstrap das médias das três sementes (3.2);
  - o IC da diferença em H5a, na conclusão e na carta;
  - um highlight sobre o voto, que substitui o highlight descritivo.
- **B3.1:** o script e o documento estão prontos. **A análise real depende de você executar o script** (comando na seção 4 de `B3_1_ANALISE_REPETICOES.md`). Enquanto isso, o manuscrito mantém a formulação conservadora da nota da Tabela 2 ("their origin was not investigated"). **A versão para submissão deve esperar o resultado do B3.1**, como você pediu.

## 9. Resultado do B3.1

- **Origem:** sementes do simulador partilhadas entre condições com o mesmo `simulationRun`. É uma característica da base, não um erro de preparação dos dados.
- **Teste externo:** sem vazamento (0 vetores em comum com o treino).
- **Efeitos medidos:**
  - 1,0% do teste pós-falha tem rótulo conflitante; excluí-lo muda o F1 em +0,002 a +0,004, sem alterar a ordem;
  - o bootstrap agrupado muda os IC em no máximo 0,0004;
  - 5,8% da validação é idêntica a linhas de treino (efeito na seleção de hiperparâmetros não medido; declarado).
- **Conclusões do artigo:** nenhuma mudou. O manuscrito v3 foi atualizado (seções 2.1, 2.4, 4.2, 4.5 e 5, e nota da Tabela 2) e tem 33 páginas.
- **Pendências opcionais:** item 7 em float64 (`--rdata`, requer pyreadr).

**Com isso, a versão v3 está pronta para submissão do ponto de vista dos resultados.** Restam as decisões da seção 7 (push, P1/P2, data da carta).
