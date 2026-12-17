# -*- coding: utf-8 -*-
"""B4: IC bootstrap do F1 macro e do MCC MÉDIOS das três sementes (convenção pós-falha).

- Unidade de reamostragem: execução de teste, estratificada por classe (B = 1000, semente 2026).
- As MESMAS execuções reamostradas são aplicadas a todos os modelos e sementes,
  o que torna pareadas as diferenças entre modelos.
- Em cada reamostra, calcula-se a métrica de cada semente e depois a média entre sementes.
- A média e o desvio-padrão ENTRE SEMENTES são apresentados separadamente.

Interpretação: o IC é condicionado aos modelos já treinados. Ele reflete a incerteza devida
à amostragem das execuções de teste, mas não incorpora integralmente a incerteza de novos
conjuntos de treinamento (as execuções de treino ficaram fixas; só a semente variou).

Uso (na pasta "Base de dados"):
    python auditoria_pre_submissao/b4_ic_media_sementes.py --resultados resultados
"""
import os
import argparse
import itertools
import numpy as np
import pandas as pd
from comum import (configurar, dir_cache, N_CLASSES, MODELOS, SEMENTES, pasta_saida, log, teste_pos_falha,
                   carregar_predicao, f1_mcc_de_cm, reamostras, salvar_json)

ap = argparse.ArgumentParser()
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--bootstrap", type=int, default=1000)
ap.add_argument("--cache", default=None, help="pasta do cache (padrão: <resultados>/cache)")
args = ap.parse_args()
configurar(args)
OUT = pasta_saida(args.resultados)
log(OUT, "B4 início")

te = teste_pos_falha(args.resultados)
inv, y, n_runs, cls_run = te["inv"], te["y"], te["n_runs"], te["cls_run"]
K2 = N_CLASSES * N_CLASSES

CM, pontual = {}, {}
for m in MODELOS:
    for sd in SEMENTES:
        yp = carregar_predicao(args.resultados, m, sd)
        if yp is None:
            continue
        idx = inv * K2 + y * N_CLASSES + yp[te["mk"]]
        CM[(m, sd)] = np.bincount(idx, minlength=n_runs * K2).reshape(n_runs, K2).astype(np.float32)
        pontual[(m, sd)] = f1_mcc_de_cm(CM[(m, sd)].sum(0).reshape(N_CLASSES, N_CLASSES))
ms = [m for m in MODELOS if all((m, sd) in CM for sd in SEMENTES)]
log(OUT, f"  modelos com as {len(SEMENTES)} sementes: {ms}")

B = args.bootstrap
bs = {m: np.zeros((B, 2)) for m in ms}            # métrica média das sementes em cada reamostra
for b, cnt in enumerate(reamostras(cls_run, B)):
    w = cnt.astype(np.float32)
    for m in ms:
        vals = [f1_mcc_de_cm((w @ CM[(m, sd)]).reshape(N_CLASSES, N_CLASSES)) for sd in SEMENTES]
        bs[m][b] = np.mean(vals, axis=0)
    if (b + 1) % 100 == 0:
        log(OUT, f"  reamostra {b + 1}/{B}")

linhas = []
for m in ms:
    pt = np.array([pontual[(m, sd)] for sd in SEMENTES])
    lo, hi = np.percentile(bs[m], [2.5, 97.5], axis=0)
    linhas.append(dict(modelo=m, f1_media_sementes=pt[:, 0].mean(), f1_dp_entre_sementes=pt[:, 0].std(ddof=1),
                       f1_ic95_inf=lo[0], f1_ic95_sup=hi[0],
                       mcc_media_sementes=pt[:, 1].mean(), mcc_dp_entre_sementes=pt[:, 1].std(ddof=1),
                       mcc_ic95_inf=lo[1], mcc_ic95_sup=hi[1],
                       **{f"f1_s{sd}": pontual[(m, sd)][0] for sd in SEMENTES}))
tab = pd.DataFrame(linhas)
tab.to_csv(os.path.join(OUT, "b4_ic_media_sementes.csv"), index=False)

dif = []
for a, b_ in itertools.combinations(ms, 2):
    dd = bs[a] - bs[b_]; lo, hi = np.percentile(dd, [2.5, 97.5], axis=0)
    pa = np.mean([pontual[(a, sd)] for sd in SEMENTES], axis=0); pb = np.mean([pontual[(b_, sd)] for sd in SEMENTES], axis=0)
    dif.append(dict(a=a, b=b_, dif_f1_pontual=pa[0] - pb[0], f1_ic95_inf=lo[0], f1_ic95_sup=hi[0],
                    dif_mcc_pontual=pa[1] - pb[1], mcc_ic95_inf=lo[1], mcc_ic95_sup=hi[1]))
pd.DataFrame(dif).to_csv(os.path.join(OUT, "b4_diferencas_media_sementes.csv"), index=False)

# conferência: médias devem coincidir com metricas_por_semente.csv (convenção pós-falha)
conf = {}
arq = os.path.join(args.resultados, "metricas_por_semente.csv")
if os.path.exists(arq):
    mm = pd.read_csv(arq)
    mm = mm[mm.convencao == "pos_falha"].groupby("modelo")[["f1_macro", "mcc"]].mean()
    t = tab.set_index("modelo")
    conf = dict(max_dif_f1=float((mm.f1_macro - t.f1_media_sementes).abs().max()),
                max_dif_mcc=float((mm.mcc - t.mcc_media_sementes).abs().max()))
    log(OUT, "  conferência com metricas_por_semente.csv:", conf)

salvar_json(dict(
    metodo="bootstrap percentil, B=%d, semente 2026, execuções reamostradas dentro de cada classe; "
           "mesmas reamostras para todos os modelos e sementes; métrica calculada por semente e depois "
           "promediada entre as sementes em cada reamostra" % B,
    interpretacao="IC condicionado aos modelos treinados; não incorpora integralmente a incerteza de novos "
                  "conjuntos de treinamento. Média e desvio-padrão entre sementes reportados separadamente.",
    conferencia=conf), os.path.join(OUT, "b4_resumo.json"))
log(OUT, "B4 concluído")
