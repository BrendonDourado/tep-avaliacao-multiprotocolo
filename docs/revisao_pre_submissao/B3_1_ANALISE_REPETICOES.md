# B3.1: Análise da origem dos vetores repetidos

**Situação:** script pronto e testado em dados sintéticos. **A execução sobre os dados reais ainda não foi feita.** Ela depende do cache, que só existe no computador do autor. As seções 5 e 6 serão preenchidas com os resultados reais quando o script for executado. Até lá, nada aqui é afirmado sobre os dados reais além do que o B3 já mediu.

Script: `auditoria_pre_submissao/b3_1_repeticoes.py`
Saídas: `resultados/auditoria_pre_submissao/b3_1_*`

Restrições respeitadas:
- não treina modelos;
- não remove registros;
- não altera resultados originais (só lê cache, manifesto e predições);
- não afirma vazamento sem evidência.

## 1. Ponto de partida (B3)

| | Treino final (5,25 M linhas) | Teste (10,08 M linhas) |
|---|---|---|
| Chaves (f, r, s) duplicadas | 0 | 0 |
| Grupos de vetores repetidos | 37.078 | 123.613 |
| Linhas nesses grupos | 310.801 | 1.807.705 |
| Grupos dentro da mesma execução | 2.268 | 21.349 |
| Grupos entre execuções da mesma condição | 0 | 0 |
| Grupos entre condições diferentes | 34.810 | 102.264 |
| Vetores comuns a treino e teste | 0 | 0 |

**Padrão que orienta a análise:** as repetições entre condições diferentes nunca envolvem duas execuções da mesma condição. Isso é compatível com uma hipótese: execuções de condições diferentes com o mesmo `simulationRun` usariam a mesma semente do simulador e seriam idênticas até a falha agir. O B3 não testou essa hipótese. O B3.1 a testa diretamente (item 3).

## 2. Método

### 2.1 Igualdade dos vetores (item 8)

- **Critério:** igualdade bit a bit dos 52 valores float32 de cada linha, tal como estão no cache. Cada linha é lida como um bloco `np.void` de 208 bytes, e as linhas são agrupadas por `np.unique`.
- **Consequências do critério:**
  - 0,0 e −0,0 contam como valores diferentes;
  - não há NaN nem infinitos nos dados (auditoria original).
- **Hash por grupo:** cada grupo recebe um hash BLAKE2b de 128 bits dos 208 bytes do vetor. A tabela de grupos é gravada em `b3_1_grupos_{train,test}.csv.gz`, com o SHA-256 do arquivo registrado no resumo. Com isso, qualquer pessoa com o cache pode refazer e conferir os grupos.

### 2.2 Definições

- **Pré-falha:** `sample ≤ 20` no treino; `sample ≤ 160` no teste.
- **Rótulo físico:** `faultNumber` se a amostra é posterior ao início da falha; 0 caso contrário. É o rótulo usado no treino do PU.
- **Tipo de grupo:**
  - mesma execução;
  - mesma condição, execuções diferentes;
  - condições diferentes (`faultNumber` distintos).
- **Subconjunto (treino):** treino ou validação, conforme o `manifesto_divisao.json` da execução original.

### 2.3 O que cada item calcula

| Item do pedido | Cálculo | Saída |
|---|---|---|
| 1. Pré × pós-falha | Classifica cada grupo como todo pré, todo pós ou misto | `b3_1_tipos_*.csv`; `resumo.json → item1_fase` |
| 2. Mesmo simulationRun e sample? | Nos grupos entre condições: mesmo r e s; mesmo r e s diferente; r diferentes | `item2_condicoes_diferentes` |
| 3. Sementes compartilhadas | Comparação direta, amostra a amostra, da execução r da falha k com a execução r da operação normal (e da falha 1), em cada s. Fração de amostras iguais antes e depois da falha; execuções idênticas à normal em todo o trecho pré-falha; mediana de amostras pós-falha até a divergência. | `b3_1_sementes_*.csv` |
| 4. Treino × validação | Grupos com linhas nos dois subconjuntos do manifesto: quantos, em que fase, com rótulo igual ou conflitante, e que fração das linhas de validação envolvem | `item4_treino_validacao` |
| 5. Manifesto | Para cada simulationRun: se cai na mesma partição em todas as 21 classes | `item5_manifesto` |
| 6. Rótulo físico igual × conflitante | Grupos e linhas com um único rótulo físico ou com rótulos diferentes; principais combinações (ex.: "0\|15") | `b3_1_rotulos_conflitantes_*.csv` |
| 7. Conversão para float32 | Com `--rdata`, relê os .RData em float64 e verifica se cada grupo float32 continua idêntico em float64 | `item7_float64` |
| 9. Implicações | Execuções ligadas a execuções de outra condição. Sobreposição treino/validação. Métricas recalculadas a partir das **predições gravadas**, com e sem as linhas repetidas do teste (todas as linhas; sem as repetidas entre condições; sem as de rótulo conflitante). | `item9_*`; `b3_1_sensibilidade_metricas.csv` |
| 9b. Bootstrap agrupado | IC de B1 (voto, RF − XGB) e de B4 (F1 macro e MCC da média das sementes, e diferenças entre modelos) com reamostragem por **simulationRun**: em cada reamostra são sorteados 500 valores de simulationRun com reposição, e as 21 execuções (uma por condição) de cada valor entram juntas. B = 1000, semente 2026. Os IC originais estratificados por classe aparecem lado a lado. | `b3_1_bootstrap_agrupado.json` |

## 3. Teste do script

Os dados sintéticos do `experimento_unificado.py` não têm sementes compartilhadas. Por isso montei um cenário próprio, com 21 classes, 20 execuções de treino e 10 de teste, em que:
- a execução r tem o mesmo ruído em todas as condições;
- cada falha altera uma variável depois do início;
- a falha 15 só age 50 amostras depois do início (e fica, até lá, idêntica à normal).

O script recuperou exatamente o que foi construído:
- todos os grupos entre condições têm o mesmo r e o mesmo s;
- o trecho pré-falha é 100% igual ao da normal em todas as falhas;
- só a falha 15 tem igualdade pós-falha (50 de 480 amostras no treino; 50 de 800 no teste);
- os grupos conflitantes são exclusivamente "0|15" e pós-falha;
- a sobreposição treino/validação foi detectada porque o manifesto embaralha cada classe separadamente.

O cenário de teste não diz nada sobre os dados reais. Ele só mostra que o script mede o que deveria.

### 3.1 Correções após a inspeção estática (revisão cruzada)

| Ponto | Situação na versão anterior | Correção |
|---|---|---|
| Tamanho das predições | As predições gravadas cobrem **todas as 10.080.000 linhas** do teste (`predict` sobre o teste inteiro, no `experimento_unificado.py`). A versão anterior comparava esse tamanho com o das 8.400.000 linhas pós-falha e, ao não bater, só registrava um aviso e **ignorava o modelo**. Nos dados reais, o item 9 teria saído vazio. O teste sintético não pegou o erro porque gerei as predições já cortadas. | Aplica a máscara pós-falha (`sample > 160`) quando a predição tem o tamanho do teste inteiro. Qualquer outro tamanho **interrompe** a execução com erro. |
| Conferência com as métricas originais | Não havia. | O F1 macro e o MCC de cada modelo e semente, com todas as linhas, têm de reproduzir `metricas_por_semente.csv` (pós-falha) com diferença ≤ 1e‑9; o voto tem de reproduzir `b1_voto_por_semente.csv`. Se não reproduzirem, a execução para. |
| Bootstrap agrupado | Não havia. | Item 9b, calculado sempre, como análise de sensibilidade. |

Novo teste sintético, com predições do tamanho do teste inteiro para 6 modelos × 3 sementes:
- métricas conferidas contra o scikit-learn (diferença ≤ 1e‑9);
- voto conferido contra a saída do B1 deste mesmo cenário (diferença 0);
- bootstrap agrupado executado.

## 4. Como executar (no seu computador)

**Atenção: este é o passo que exige você rodar o script.** Ele lê o cache inteiro do teste (≈2 GB) e precisa de cerca de 6 a 8 GB de RAM livre. Não treina nada. Deve levar de 10 a 30 minutos; o bootstrap agrupado é a parte mais longa e mostra o progresso a cada 200 reamostras.

Na pasta onde estão `auditoria_pre_submissao\` e `resultados\` (a mesma em que você rodou B1–B4). Ele precisa das saídas de B1 e B4 que já estão em `resultados\auditoria_pre_submissao\` para a conferência e a comparação:

```
python auditoria_pre_submissao\b3_1_repeticoes.py --resultados resultados --cache "CAMINHO_DO_CACHE"
```

O caminho do cache é o mesmo que você passou ao B1–B4. Se o cache está em `resultados\cache`, basta omitir `--cache`.

**Opcional (item 7).** Só se o pyreadr estiver instalado e houver ≈10 GB livres:

```
python auditoria_pre_submissao\b3_1_repeticoes.py --resultados resultados --cache "CAMINHO_DO_CACHE" --rdata "PASTA_DOS_RDATA"
```

Depois, envie a pasta `resultados\auditoria_pre_submissao\` (os arquivos `b3_1_*` e o `log_auditoria.txt`). Com eles eu preencho as seções 5 e 6 e ajusto o manuscrito.

## 5. Resultados reais

*A preencher com `b3_1_resumo.json`.*

## 6. Implicações para o artigo (critérios definidos antes de ver os resultados)

Os critérios abaixo foram fixados antes da execução, para que a conclusão não seja escolhida depois de ver os números.

| Se o B3.1 mostrar… | Leitura | Ação no manuscrito |
|---|---|---|
| Repetições entre condições só pré-falha, com mesmo r e s, e rótulo físico igual (normal) | Sementes compartilhadas entre condições no simulador. As linhas repetidas têm o mesmo rótulo e não há conflito de rótulo nem vetor comum a treino e teste. | Descrever a origem na nota da Tabela 2 e em 2.1. Na ameaça "Variação das execuções", dizer que execuções de mesmo `simulationRun` em condições diferentes não são independentes no trecho pré-falha. |
| Também há repetições pós-falha com rótulos conflitantes (ex.: normal × falha que ainda não agiu) | Parte do erro irredutível sob rótulo físico. Pode contribuir para o bloco normal–3–9–15. | Idem, mais a fração de linhas conflitantes por falha e a sensibilidade das métricas (item 9). Citar como hipótese compatível, não como causa demonstrada do bloco. |
| Grupos que cruzam treino e validação | A seleção de hiperparâmetros viu vetores idênticos a vetores de treino. O teste não é afetado (0 vetores em comum). | Acrescentar à ameaça "Validação interna" / seleção, com a fração das linhas de validação afetadas. |
| Execuções de teste de classes diferentes ligadas entre si | O bootstrap estratificado por classe trata essas execuções como independentes. Descartar o trecho pré-falha não garante independência. | Comparar com o bootstrap agrupado (item 9b). Se as conclusões se mantêm (IC agrupados excluem o zero), declarar a dependência e reportar os IC agrupados. Se alguma diferença deixar de excluir o zero, rever a afirmação correspondente. |
| Grupos float32 que se separam em float64 | A coincidência vem, em parte, da conversão de precisão. | Informar quantos grupos são artefato. |
| Métricas praticamente inalteradas sem as linhas repetidas | As conclusões não dependem das repetições. | Uma frase com a variação máxima. |

**Quanto ao bootstrap**, a reamostragem original é por execução dentro de cada classe, e trata como independentes as execuções de mesmo `simulationRun` em condições diferentes.
- Se essas execuções compartilham semente ou condições iniciais, a dependência entre elas **não fica necessariamente eliminada** quando se descarta o trecho pré-falha. A semente comum pode reger também as perturbações aleatórias depois do início da falha, e as trajetórias pós-falha podem continuar correlacionadas mesmo sem vetores idênticos.
- O bootstrap agrupado por `simulationRun` (item 9b) mede quanto os IC mudam quando essa dependência é respeitada. Se os IC agrupados forem mais largos, o manuscrito passará a reportá-los (ou ambos), com a mudança declarada.
- Os IC continuam condicionais aos modelos treinados.

**Quanto à seleção de hiperparâmetros**, ela usou a validação do manifesto. Os vetores repetidos entre treino e validação só afetam essa etapa, não a avaliação final no teste externo.
