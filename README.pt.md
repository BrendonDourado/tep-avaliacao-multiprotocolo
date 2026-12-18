# Avaliação multiprotocolo de métodos clássicos de aprendizado de máquina no diagnóstico de falhas do Tennessee Eastman Process

> English version: [README.md](README.md). A versão em inglês é a referência para a submissão.

Código, manifestos e resultados do artigo:

> ROCHA, A. R. F.; BERNARDO, A. F. S.; SANTOS, B. E. D.; COELHO, C. J. *Predictive performance and computational cost of classical machine learning for fault diagnosis in the Tennessee Eastman process: a multi-protocol evaluation*. Manuscrito submetido à *Computers & Chemical Engineering*, 2026.

Repositório: https://github.com/BrendonDourado/tep-avaliacao-multiprotocolo

> **Branch `revisao-pre-submissao`.** Contém as correções documentais da revisão pré-submissão (dez/2026). A versão anterior está preservada no `main` e na tag `v1.0-pre-revisao`. As mudanças e suas justificativas estão em `CHANGELOG_CIENTIFICO.md`.

## Conteúdo

| Caminho | O que é |
| --- | --- |
| `experimento_unificado.py` | Script do protocolo unificado (PU): preparação, busca de hiperparâmetros, treino final, estatística, piloto, figuras e ablações. **Ver "Versão do código" abaixo.** |
| `requirements.txt` | Dependências; as versões registradas na execução estão fixadas |
| `resultados/manifesto_divisao.json` | Execuções de treino e validação por classe (semente 42) e impressão digital SHA-256 |
| `resultados/config_congelada.json` | Configurações congeladas pela validação antes do teste |
| `resultados/busca_hiperparametros.csv` | Grade completa avaliada na validação |
| `resultados/metricas_*.csv` | F1 macro, MCC e acurácias por modelo, semente e convenção de rótulo; métricas por classe |
| `resultados/bootstrap_*.csv`, `friedman.json`, `wilcoxon_holm.csv` | Inferência estatística por execução (predições da semente 42) |
| `resultados/custos.csv` | Tempos de treino e inferência, tamanho do modelo e aumento máximo de memória (ver "Unidades") |
| `resultados/voto_majoritario.csv`, `piloto_*.csv` | Avaliação por execução (semente 42) e efeito da unidade de divisão |
| `resultados/ablacao.csv` | Ablações de configurações (RF com profundidade 30; GB sem parada antecipada, 200 iterações) |
| `resultados/ambiente.json` | Equipamento e versões das bibliotecas |
| `resultados/log.txt` | Log de execução (registra horas, sem datas; as datas vêm do registro de data dos arquivos) |
| `auditoria_pre_submissao/` | Scripts B1–B4 da revisão pré-submissão, que só leem resultados existentes |
| `figuras_manuscrito/` | Script e valores de entrada das Figuras 1–4 do manuscrito |
| `material_suplementar/S1_trabalhos_tabela1.md` | Os treze trabalhos da Tabela 1 |

## Dados

Os dados não estão no repositório. Baixe os quatro arquivos `.RData` de Rieth et al. (2017) no Harvard Dataverse: https://doi.org/10.7910/DVN/6C3JR1. SHA-256 das cópias usadas (conferidas pelo script B2 em 17/12/2026; `resultados/auditoria_pre_submissao/b2_integridade.json`):

| Arquivo | SHA-256 | Bytes |
| --- | --- | --- |
| TEP_FaultFree_Training.RData | `12d1055b852763fac09ef36bd7c9612a800c8bf7b6f75f344d12119206f9e940` | 24.678.017 |
| TEP_Faulty_Training.RData | `058df8bd90c5f575f44d2f6085bdd3bc3662e3e9cc25a50e34af42be3748952b` | 494.063.194 |
| TEP_FaultFree_Testing.RData | `4f45afafa469793eeb7203fb9ed10ed0b1724c73c9c95537f15a0889ade0ebd4` | 47.327.663 |
| TEP_Faulty_Testing.RData | `c2f1aabc77498efda4d5f9ad81ecc829e2fcd98752b84cf5b2a06558cabacc36` | 836.882.037 |

## Versão do código (leia antes de reproduzir)

- **A versão exata do script usada na execução principal (9–10/11/2026) não foi arquivada.** O arquivo deste repositório foi modificado em 11/11/2026 para incluir a etapa `ablacao`, e depois recebeu as correções documentais desta revisão. Ele **não** deve ser tratado como a versão original.
- Diferenças conhecidas em relação à execução principal:
  - SVM: os modelos salvos têm `max_iter=50` e convergiram em 30 épocas. A versão de 11/11 trazia 200. Esta versão volta a 50, valor lido nos próprios modelos. A diferença não altera o resultado, porque a parada ocorreu antes de ambos os limites.
  - Uma versão anterior do script (do início do projeto) difere também na forma de gravar `custos.csv` e de escrever a máscara da convenção pós-falha. Não se sabe qual das duas formas foi executada. As duas máscaras são logicamente equivalentes, e `custos.csv` contém as 18 linhas esperadas (6 modelos × 3 sementes), sem duplicatas.
- **Equivalência:** como a versão executada não foi preservada, a equivalência entre ela e a versão publicada não pode ser verificada por completo. Os resultados do artigo foram conferidos contra os artefatos gravados da execução (modelos, predições, configurações congeladas, métricas e log), e não regenerados com este script.
- Esta versão acrescenta verificações que não entram no cálculo das métricas:
  - a verificação do SHA-256 do manifesto;
  - a verificação de compatibilidade do cache, que recusa um cache `--rapido` ou `--sintetico` numa execução completa.

## Impressão digital do manifesto (SHA-256)

`8fa78e209c2fc800e98a5c4a9faa8d2766c25795d99a8a57ed879e13dd03bb67`

**Procedimento:**

```python
man = {"semente": 42, "treino": {c: [...]}, "validacao": {c: [...]}}   # c = classe como int (0..20)
sha256(json.dumps(man, sort_keys=True).encode("utf-8"))
```

Ao reler `manifesto_divisao.json`, as chaves de classe viram texto ("0", "1", "10", …) e `sort_keys` muda a ordem. Converta-as para `int` antes de recalcular, como fazem `hash_manifesto()` e o script B2. O modo sintético de teste (`--sintetico --rapido`) produz outro manifesto, com hash `091129ecf5aab406…`; esse valor **não** corresponde ao experimento.

## Unidades

- Tamanhos de modelo e memória em `custos.csv` estão em **MiB** (2²⁰ bytes), embora as colunas se chamem `tamanho_mb` e `pico_mem_*_mb`.
- `pico_mem_treino_mb` é o **maior aumento** do RSS do processo durante o ajuste, em relação ao RSS antes do ajuste (que já inclui ≈3,5 GiB de dados carregados), amostrado a cada 50 ms. Não é o pico absoluto.

## Como reproduzir

```
pip install -r requirements.txt
python experimento_unificado.py --etapa tudo --dados <pasta com os .RData>
python experimento_unificado.py --etapa ablacao --dados <pasta com os .RData>
python figuras_manuscrito/gerar_figuras_manuscrito.py --resultados resultados
```

Teste rápido (minutos): `python experimento_unificado.py --etapa tudo --rapido --sintetico --saida teste_rapido`. Use sempre outra `--saida`; a verificação de cache recusa misturar os modos.

**Ambiente usado:** AMD Ryzen 7 5700X (8 núcleos), 32 GB, Windows 11, Python 3.14.5, scikit-learn 1.9.1, XGBoost 3.4.1. O limite de threads foi de 8 para todos os modelos; a árvore de decisão do scikit-learn é sequencial. O experimento completo levou cerca de 12 horas.

### Revisão pré-submissão (sem novo treinamento)

Na pasta que contém `resultados/` e os `.RData`:

```
python auditoria_pre_submissao/b1_voto_majoritario.py --resultados resultados
python auditoria_pre_submissao/b2_integridade.py --dados . --resultados resultados
python auditoria_pre_submissao/b3_auditoria_dados.py --resultados resultados
python auditoria_pre_submissao/b4_ic_media_sementes.py --resultados resultados
python auditoria_pre_submissao/b3_1_repeticoes.py --resultados resultados   # depois de B1 e B4
```

As saídas vão para `resultados/auditoria_pre_submissao/`; nenhum arquivo original é alterado.

## Protocolos P1, P2 e P3

- **P3:** código e resultados públicos em https://github.com/ricardoarfr/MEI0028-modelagem-e-simulacao.
- **P1 e P2:** o código ainda não está publicado. A publicação depende da autorização dos respectivos autores. As configurações estão nas Tabelas 3 e 4 do artigo, e os valores usados nas figuras estão em `figuras_manuscrito/valores_protocolos_individuais.csv`, com a fonte de cada número.

## Resultados das verificações pré-submissão (B1–B4)

Os arquivos de saída dos scripts B1–B4 estão em `resultados/auditoria_pre_submissao/`. Eles foram gerados a partir dos modelos, predições e cache da execução principal, sem novo treinamento, e não substituem nenhum arquivo original.

- **B1 (voto majoritário, três sementes):** RF 0,883 ± 0,001; XGB 0,862 ± 0,001; GB 0,860 ± 0,001; AD 0,850 ± 0,001 (F1 macro por execução). RF − XGB na média das sementes: 0,021 [IC 95%: 0,018; 0,023]. Em empate, vence a classe de menor índice entre as empatadas. Contar os empates como erro muda o F1 em no máximo 0,002.
- **B2 (integridade):** SHA-256 dos quatro arquivos (tabela acima); impressão digital do manifesto conferida; cache consistente (4.200.000 linhas de treino e 1.050.000 de validação).
- **B3 (dados):** nenhuma chave duplicada; vetores idênticos com chaves diferentes dentro da mesma execução e entre condições diferentes, nunca entre execuções da mesma condição; nenhum vetor comum a treino e teste (origem: ver B3.1). Distribuição de classes conforme o esperado.
- **B3.1 (origem das repetições):** execuções de condições diferentes com o mesmo `simulationRun` partilham a semente do simulador. São idênticas antes da falha (100% das amostras, 500 execuções, todas as falhas) e, nas falhas 8–13, 16–18 e 20, nas primeiras amostras depois dela. No teste pós-falha, 1,0% das amostras tem rótulo físico conflitante; excluí-las muda o F1 macro em +0,0020 a +0,0045, sem alterar a ordem. O bootstrap agrupado por `simulationRun` muda os limites dos IC em no máximo 0,0004. Ver `docs/revisao_pre_submissao/B3_1_ANALISE_REPETICOES.md`.
- **B4 (IC da média das sementes):** ver Tabela 6 do artigo e `b4_ic_media_sementes.csv`.

## Licença

O código-fonte escrito pelos autores (arquivos `*.py`) é distribuído sob a licença MIT (`LICENSE`). A licença não cobre nem relicencia os dados TEP de Rieth et al. (2017), que não são redistribuídos aqui; o código e os resultados do P3; e o texto do manuscrito. Como citar: `CITATION.cff`. Versão v1.0.0 arquivada no Zenodo: https://doi.org/10.5281/zenodo.25389443
