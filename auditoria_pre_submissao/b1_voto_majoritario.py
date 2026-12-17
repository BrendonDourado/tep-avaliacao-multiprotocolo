# -*- coding: utf-8 -*-
"""B1: voto majoritário por execução (convenção pós-falha), para todas as sementes,
com IC bootstrap pareado e estratificado por classe da diferença Random Forest − XGBoost.

Regra de desempate (a mesma do experimento original, estatistica() linha 406):
    np.bincount(...).argmax() → em caso de empate, vence a MENOR classe (0 = normal).
O script também informa o número de empates e uma análise de sensibilidade em que
toda execução empatada conta como erro (cenário conservador).

Uso (na pasta "Base de dados"):
    python auditoria_pre_submissao/b1_voto_majoritario.py --resultados resultados
"""
import os
import argparse
import itertools
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, accuracy_score
from comum import (configurar, dir_cache, N_CLASSES, MODELOS, SEMENTES, pasta_saida, log, teste_pos_falha,
                   carregar_predicao, f1_mcc_de_cm, reamostras, salvar_json)

ap = argparse.ArgumentParser()
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--bootstrap", type=int, default=1000)
ap.add_argument("--cache", default=None, help="pasta do cache (padrão: <resultados>/cache)")
args = ap.parse_args()
configurar(args)
OUT = pasta_saida(args.resultados)
log(OUT, "B1 início")

te = teste_pos_falha(args.resultados)
inv, cls_run, n_runs = te["inv"], te["cls_run"], te["n_runs"]
labels = list(range(N_CLASSES))

linhas, votos = [], {}
for m in MODELOS:
    for sd in SEMENTES:
        yp = carregar_predicao(args.resultados, m, sd)
        if yp is None:
            log(OUT, f"  {m} s{sd}: predição ausente; ignorada"); continue
        yp = yp[te["mk"]]
        cont = np.bincount(inv * N_CLASSES + yp, minlength=n_runs * N_CLASSES).reshape(n_runs, N_CLASSES)
        maj = cont.argmax(1)                                   # regra original: empate → menor classe
        empate = (cont == cont.max(1, keepdims=True)).sum(1) > 1
        maj_cons = np.where(empate, -1, maj)                   # empate contado como erro
        votos[(m, sd)] = maj
        linhas.append(dict(
            modelo=m, semente=sd,
            f1_macro_execucao=f1_score(cls_run, maj, average="macro", labels=labels, zero_division=0),
            acc_execucao=accuracy_score(cls_run, maj),
            n_execucoes=n_runs, n_empates=int(empate.sum()),
            n_empates_resolvidos_como_normal=int((empate & (maj == 0)).sum()),
            f1_macro_execucao_empate_como_erro=f1_score(cls_run, maj_cons, average="macro", labels=labels, zero_division=0)))
        log(OUT, f"  {m} s{sd}: F1 por execução = {linhas[-1]['f1_macro_execucao']:.4f}; empates = {int(empate.sum())}")
res = pd.DataFrame(linhas)
res.to_csv(os.path.join(OUT, "b1_voto_por_semente.csv"), index=False)

# conferência com o arquivo original (semente 42)
orig = os.path.join(args.resultados, "voto_majoritario.csv")
conferencia = {}
if os.path.exists(orig):
    o = pd.read_csv(orig).set_index("modelo")["f1_macro_execucao"]
    n = res[res.semente == SEMENTES[0]].set_index("modelo")["f1_macro_execucao"]
    dif = (o - n).abs().dropna()
    conferencia = {"max_dif_vs_voto_majoritario_csv": float(dif.max()) if len(dif) else None,
                   "confere": bool(len(dif) and dif.max() < 1e-12)}
    log(OUT, "  conferência com voto_majoritario.csv (semente 42):", conferencia)

# resumo por modelo: média e desvio-padrão entre sementes
resumo = res.groupby("modelo").agg(f1_media=("f1_macro_execucao", "mean"), f1_dp=("f1_macro_execucao", "std"),
                                   acc_media=("acc_execucao", "mean"), empates_media=("n_empates", "mean"),
                                   n_sementes=("semente", "count")).reindex(MODELOS).dropna(how="all")
resumo.to_csv(os.path.join(OUT, "b1_voto_resumo_modelos.csv"))

# bootstrap pareado e estratificado: RF − XGB, por semente e na média das sementes
ses = [sd for sd in SEMENTES if ("RF", sd) in votos and ("XGB", sd) in votos]
B = args.bootstrap
# cada execução contribui com uma célula (classe verdadeira, voto) da matriz de confusão
celula = {k: cls_run * N_CLASSES + v for k, v in votos.items()}
stats = {k: np.zeros(B) for k in [f"s{sd}" for sd in ses] + ["media_sementes"]}
for b, cnt in enumerate(reamostras(cls_run, B)):
    f1 = {}
    for k in [("RF", sd) for sd in ses] + [("XGB", sd) for sd in ses]:
        cm = np.bincount(celula[k], weights=cnt, minlength=N_CLASSES * N_CLASSES).reshape(N_CLASSES, N_CLASSES)
        f1[k] = f1_mcc_de_cm(cm)[0]
    for sd in ses:
        stats[f"s{sd}"][b] = f1[("RF", sd)] - f1[("XGB", sd)]
    stats["media_sementes"][b] = np.mean([f1[("RF", sd)] for sd in ses]) - np.mean([f1[("XGB", sd)] for sd in ses])

pontual = {f"s{sd}": float(res.query("modelo=='RF' and semente==@sd").f1_macro_execucao.iloc[0]
                           - res.query("modelo=='XGB' and semente==@sd").f1_macro_execucao.iloc[0]) for sd in ses}
if ses:
    pontual["media_sementes"] = float(np.mean([res.query("modelo=='RF' and semente==@sd").f1_macro_execucao.iloc[0] for sd in ses])
                                      - np.mean([res.query("modelo=='XGB' and semente==@sd").f1_macro_execucao.iloc[0] for sd in ses]))
dif = []
for k, v in stats.items():
    lo, hi = np.percentile(v, [2.5, 97.5])
    dif.append(dict(comparacao="RF - XGB", sementes=k, dif_pontual=pontual.get(k), ic95_inf=lo, ic95_sup=hi,
                    prop_reamostras_RF_maior=float((v > 0).mean()), B=B))
pd.DataFrame(dif).to_csv(os.path.join(OUT, "b1_diferenca_RF_XGB.csv"), index=False)

salvar_json(dict(
    descricao="Voto majoritário por execução (convenção pós-falha: amostras 161–960 de cada execução de teste)",
    regra_desempate="np.bincount(...).argmax(): em empate vence a menor classe (0 = normal), igual ao experimento original",
    analise_sensibilidade="f1_macro_execucao_empate_como_erro: execuções empatadas contadas como erro",
    bootstrap=dict(B=B, semente=2026, unidade="execução", estratificado_por="classe", pareado=True, ic="percentil 2,5–97,5"),
    conferencia_semente_42=conferencia,
    observacao="IC condicionado aos modelos treinados; não incorpora a variabilidade de novos conjuntos de treinamento."),
    os.path.join(OUT, "b1_resumo.json"))
log(OUT, "B1 concluído")
