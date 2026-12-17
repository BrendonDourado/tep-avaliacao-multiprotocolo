# -*- coding: utf-8 -*-
"""B3: auditoria dos dados no cache do PU.

1. Duplicatas de identificadores (faultNumber, simulationRun, sample) em cada partição.
2. Vetores idênticos das 52 variáveis: dentro da mesma execução, entre execuções da mesma
   classe, entre classes e entre partições (treino × teste).
3. Distribuição real das classes após a rotulagem:
   - treino (rótulo físico), total e nos subconjuntos treino/validação do manifesto;
   - teste nas três convenções (pós-falha, rótulo físico, rótulo da execução).

Como distinguir duplicatas legítimas de problemas de integridade:
- chave repetida (mesmos f, r, s em duas linhas) = problema de integridade;
- vetor idêntico com chaves diferentes NÃO é necessariamente erro, mas exige explicação.
  Para variáveis contínuas de simulação, a coincidência exata é improvável. Atenção: o cache
  guarda float32 (o .RData guarda float64), e a conversão pode criar coincidências que não
  existem no original. A opção --verificar-rdata repete a checagem de vetores em float64
  (requer pyreadr e ≈10 GB de RAM livre).
- vetor idêntico entre treino e teste seria indício de vazamento.

Uso (na pasta "Base de dados"):
    python auditoria_pre_submissao/b3_auditoria_dados.py --resultados resultados
"""
import os
import json
import argparse
import numpy as np
import pandas as pd
from comum import configurar, dir_cache, N_CLASSES, ONSET, pasta_saida, log, salvar_json

ap = argparse.ArgumentParser()
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--dados", default=".")
ap.add_argument("--verificar-rdata", action="store_true")
ap.add_argument("--cache", default=None, help="pasta do cache (padrão: <resultados>/cache)")
args = ap.parse_args()
configurar(args)
OUT = pasta_saida(args.resultados)
log(OUT, "B3 início")


def linhas_void(X):
    X = np.ascontiguousarray(X)
    return X.view(np.dtype((np.void, X.dtype.itemsize * X.shape[1]))).ravel()


def duplicatas_vetores(X, f, r, s):
    """agrupa linhas com vetor idêntico e classifica cada grupo"""
    v = linhas_void(X)
    _, idx, inv, cnt = np.unique(v, return_index=True, return_inverse=True, return_counts=True)
    rep = np.where(cnt > 1)[0]
    res = dict(linhas=int(len(v)), vetores_distintos=int(len(cnt)), grupos_repetidos=int(len(rep)),
               linhas_em_grupos_repetidos=int(cnt[rep].sum()) if len(rep) else 0,
               grupos_mesma_execucao=0, grupos_mesma_classe_execucoes_diferentes=0, grupos_classes_diferentes=0,
               exemplos=[])
    if len(rep):
        sel = np.isin(inv, rep)
        df = pd.DataFrame(dict(g=inv[sel], f=f[sel], r=r[sel], s=s[sel]))
        for g, d in df.groupby("g"):
            if d.f.nunique() > 1:
                res["grupos_classes_diferentes"] += 1
            elif d.r.nunique() > 1:
                res["grupos_mesma_classe_execucoes_diferentes"] += 1
            else:
                res["grupos_mesma_execucao"] += 1
            if len(res["exemplos"]) < 20:
                res["exemplos"].append(d[["f", "r", "s"]].astype(int).to_dict("records"))
    return res, v[idx]                      # também devolve os vetores distintos


relatorio, distintos = {}, {}
for part in ("train", "test"):
    d = np.load(os.path.join(dir_cache(args.resultados), f"{part}.npz"))
    f, r, s = d["f"].astype(np.int64), d["r"].astype(np.int64), d["s"].astype(np.int64)
    chave = (f * 1000 + r) * 1000 + s
    n_chaves = len(np.unique(chave))
    rp = {"linhas": int(len(f)), "chaves_duplicadas": int(len(f) - n_chaves)}
    X = d["X"]
    rp["vetores"], distintos[part] = duplicatas_vetores(X, f, r, s)
    del X
    log(OUT, f"  {part}: {rp['linhas']:,} linhas; chaves duplicadas = {rp['chaves_duplicadas']}; "
             f"grupos de vetores repetidos = {rp['vetores']['grupos_repetidos']}")
    # distribuição das classes após a rotulagem
    y_fis = np.where(s > ONSET[part], f, 0)
    if part == "train":
        man = json.load(open(os.path.join(args.resultados, "manifesto_divisao.json"), encoding="utf-8"))
        tr = np.zeros(len(f), bool); va = np.zeros(len(f), bool)
        for c in range(N_CLASSES):
            sel = f == c
            tr |= sel & np.isin(r, man["treino"][str(c)])
            va |= sel & np.isin(r, man["validacao"][str(c)])
        dist = pd.DataFrame({"total_treino_final (treino+validação)": np.bincount(y_fis, minlength=N_CLASSES),
                             "treino (400 execuções/classe)": np.bincount(y_fis[tr], minlength=N_CLASSES),
                             "validação (100 execuções/classe)": np.bincount(y_fis[va], minlength=N_CLASSES)})
    else:
        mk = s > ONSET["test"]
        dist = pd.DataFrame({"pos_falha": np.bincount(y_fis[mk], minlength=N_CLASSES),
                             "rotulo_fisico": np.bincount(y_fis, minlength=N_CLASSES),
                             "rotulo_execucao": np.bincount(f, minlength=N_CLASSES)})
    dist.index.name = "classe"
    dist.to_csv(os.path.join(OUT, f"b3_distribuicao_classes_{part}.csv"))
    rp["distribuicao_classes"] = {k: dict(normal=int(v.iloc[0]), falha_min=int(v.iloc[1:].min()),
                                          falha_max=int(v.iloc[1:].max()), total=int(v.sum()))
                                  for k, v in dist.items()}
    relatorio[part] = rp

# vetores idênticos entre partições (indício de vazamento)
comum = np.intersect1d(distintos["train"], distintos["test"])
relatorio["vetores_identicos_entre_treino_e_teste"] = int(len(comum))
log(OUT, f"  vetores idênticos entre treino e teste: {len(comum)}")

if args.verificar_rdata:
    import pyreadr
    for part, nomes in {"train": ["TEP_FaultFree_Training.RData", "TEP_Faulty_Training.RData"],
                        "test": ["TEP_FaultFree_Testing.RData", "TEP_Faulty_Testing.RData"]}.items():
        tot = 0
        for nome in nomes:
            df = next(iter(pyreadr.read_r(os.path.join(args.dados, nome)).values()))
            X = df.drop(columns=["faultNumber", "simulationRun", "sample"]).to_numpy(np.float64)
            tot += int(len(X) - len(np.unique(linhas_void(X))))
            del df, X
        relatorio[part]["vetores_repetidos_float64_dentro_de_cada_arquivo"] = tot
        log(OUT, f"  {part} (float64, por arquivo): linhas repetidas = {tot}")

relatorio["esperado_por_construcao"] = {
    "treino_final_rotulo_fisico": "normal = 500×500 + 20 falhas × 500 execuções × 20 amostras = 450.000; "
                                  "cada falha = 500 × (500 − 20) = 240.000; total = 5.250.000",
    "teste_pos_falha": "cada classe = 500 × 800 = 400.000; total = 8.400.000",
    "teste_rotulo_fisico": "normal = 500×960 + 20 × 500 × 160 = 2.080.000; cada falha = 400.000"}
salvar_json(relatorio, os.path.join(OUT, "b3_auditoria_dados.json"))
log(OUT, "B3 concluído")
