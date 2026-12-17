# -*- coding: utf-8 -*-
"""B3.1 – Origem dos vetores repetidos (EXP-003, complemento).

Só LÊ o cache, o manifesto e as predições já gravadas do protocolo unificado (PU).
Grava apenas em <resultados>/auditoria_pre_submissao/b3_1_*. Não treina modelos,
não remove registros e não altera nenhum resultado original.

Perguntas (numeração do pedido):
 1. repetições pré-falha × pós-falha;
 2. repetições entre condições diferentes têm o mesmo simulationRun e sample?
 3. as condições compartilham sementes/condições iniciais? (comparação direta, amostra a amostra,
    da execução r de cada falha com a execução r da operação normal e da falha 1);
 4. vetores idênticos entre os subconjuntos de treino e validação do manifesto;
 5. o manifesto coloca o mesmo simulationRun na mesma partição em todas as classes?
 6. repetições com rótulo físico igual × conflitante;
 7. coincidências criadas pela conversão para float32 (opção --rdata, refaz em float64);
 8. método de igualdade documentado; hash de cada grupo gravado;
 9. implicações: execuções do teste ligadas entre si, sobreposição treino/validação e
    sensibilidade das métricas (predições gravadas) à exclusão das linhas repetidas.

Igualdade de vetores: igualdade BIT A BIT dos 52 valores float32 da linha (visão np.void de
208 bytes, agrupada por np.unique). Consequências: 0.0 e -0.0 contam como diferentes; não há NaN
nos dados (auditoria). Cada grupo recebe um hash BLAKE2b de 128 bits dos 208 bytes.

Uso (na pasta do projeto; ~6–8 GB de RAM livre para o teste):
    python auditoria_pre_submissao/b3_1_repeticoes.py --resultados resultados --cache <pasta_do_cache>
Opcional (item 7, requer pyreadr e ~10 GB livres):
    ... --rdata "pasta com os 4 .RData"
"""
import os
import json
import hashlib
import argparse
import numpy as np
import pandas as pd
from comum import (configurar, dir_cache, N_CLASSES, ONSET, MODELOS, SEMENTES, pasta_saida, log,
                   salvar_json, f1_mcc_de_cm)

ap = argparse.ArgumentParser()
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--cache", default=None, help="pasta do cache (padrão: <resultados>/cache)")
ap.add_argument("--rdata", default=None, help="pasta dos .RData para refazer a igualdade em float64 (item 7)")
args = ap.parse_args()
configurar(args)
OUT = pasta_saida(args.resultados)
P = lambda nome: os.path.join(OUT, "b3_1_" + nome)
log(OUT, "B3.1 início")

man = json.load(open(os.path.join(args.resultados, "manifesto_divisao.json"), encoding="utf-8"))
TR = {int(c): set(v) for c, v in man["treino"].items()}
VA = {int(c): set(v) for c, v in man["validacao"].items()}
REL = {}


def void(X):
    X = np.ascontiguousarray(X)
    return X.view(np.dtype((np.void, X.dtype.itemsize * X.shape[1]))).ravel()


def sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as fh:
        for bloco in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def subconjunto(part, f, r):
    if part == "test":
        return np.full(len(f), "teste", dtype=object)
    out = np.full(len(f), "fora", dtype=object)
    for c in range(N_CLASSES):
        m = f == c
        out[m & np.isin(r, list(TR[c]))] = "treino"
        out[m & np.isin(r, list(VA[c]))] = "validacao"
    return out


# ---------------------------------------------------------------- item 5: manifesto
pos = {}
for c in range(N_CLASSES):
    for x in TR[c]:
        pos.setdefault(x, set()).add("treino")
    for x in VA[c]:
        pos.setdefault(x, set()).add("validacao")
consist = sum(len(v) == 1 for v in pos.values())
REL["item5_manifesto"] = dict(
    simulationRun_distintos=len(pos), mesma_particao_em_todas_as_classes=consist,
    particao_varia_entre_classes=len(pos) - consist,
    nota="o manifesto embaralha as execuções de cada classe separadamente (mesmo gerador, em sequência); "
         "um mesmo simulationRun pode ir para treino numa classe e para validação noutra")
log(OUT, "item 5:", REL["item5_manifesto"])

linhas_rep_teste = {}          # para o item 9

for part in ("train", "test"):
    onset = ONSET[part]
    d = np.load(os.path.join(dir_cache(args.resultados), f"{part}.npz"))
    f, r, s = d["f"].astype(np.int64), d["r"].astype(np.int64), d["s"].astype(np.int64)
    X = d["X"]
    n = len(f)
    log(OUT, part, "linhas:", n)

    # ------------------------------------------------------------ agrupamento bit a bit
    v = void(X)
    _, idx_rep, inv, cnt = np.unique(v, return_index=True, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    rep = cnt[inv] > 1
    rows = np.where(rep)[0]
    log(OUT, part, "linhas em grupos repetidos:", len(rows), "grupos:", int((cnt > 1).sum()))
    y_fis = np.where(s > onset, f, 0)
    df = pd.DataFrame(dict(g=inv[rows], f=f[rows], r=r[rows], s=s[rows], pre=s[rows] <= onset,
                           y=y_fis[rows], subconj=subconjunto(part, f[rows], r[rows]), linha=rows))
    df["run"] = df.f * 10000 + df.r
    G = df.groupby("g").agg(n=("f", "size"), nf=("f", "nunique"), nr=("r", "nunique"), ns=("s", "nunique"),
                            nrun=("run", "nunique"), npre=("pre", "sum"), ny=("y", "nunique"),
                            nsub=("subconj", "nunique"), s_min=("s", "min"), s_max=("s", "max"))
    G["tipo"] = np.select([G.nrun == 1, G.nf == 1], ["mesma_execucao", "mesma_condicao_execucoes_diferentes"],
                          "condicoes_diferentes")
    G["fase"] = np.select([G.npre == G.n, G.npre == 0], ["pre", "pos"], "misto")
    G["rotulo_fisico"] = np.where(G.ny == 1, "igual", "conflitante")
    G["mesmo_r_e_s"] = (G.nr == 1) & (G.ns == 1)
    G["mesmo_r"] = G.nr == 1
    classes = df.groupby("g").f.apply(lambda x: "|".join(map(str, sorted(set(x)))))
    rot = df.groupby("g").y.apply(lambda x: "|".join(map(str, sorted(set(x)))))
    G["classes"] = classes
    G["rotulos_fisicos"] = rot

    # ------------------------------------------------------------ item 8: hash por grupo
    rep_groups = G.index.to_numpy()
    G["hash_blake2b_128"] = [hashlib.blake2b(v[idx_rep[g]].tobytes(), digest_size=16).hexdigest() for g in rep_groups]
    arq = P(f"grupos_{part}.csv.gz")
    G.reset_index(drop=True).to_csv(arq, index=False, compression={"method": "gzip", "mtime": 0})

    # ------------------------------------------------------------ itens 1, 2, 6
    tab = (G.groupby(["tipo", "fase", "rotulo_fisico"]).agg(grupos=("n", "size"), linhas=("n", "sum"))
           .reset_index())
    tab.to_csv(P(f"tipos_{part}.csv"), index=False)
    cd = G[G.tipo == "condicoes_diferentes"]
    conf = G[G.rotulo_fisico == "conflitante"]
    pares = (conf.groupby("rotulos_fisicos").agg(grupos=("n", "size"), linhas=("n", "sum"))
             .sort_values("linhas", ascending=False).reset_index())
    pares.to_csv(P(f"rotulos_conflitantes_{part}.csv"), index=False)
    res = dict(
        linhas=n, grupos_repetidos=int(len(G)), linhas_em_grupos_repetidos=int(G.n.sum()),
        item1_fase={k: dict(grupos=int((G.fase == k).sum()), linhas=int(G.n[G.fase == k].sum()))
                    for k in ("pre", "pos", "misto")},
        item2_condicoes_diferentes=dict(
            grupos=int(len(cd)), mesmo_simulationRun_e_sample=int(cd.mesmo_r_e_s.sum()),
            mesmo_simulationRun_sample_diferente=int((cd.mesmo_r & ~cd.mesmo_r_e_s).sum()),
            simulationRun_diferentes=int((~cd.mesmo_r).sum()),
            por_fase={k: int((cd.fase == k).sum()) for k in ("pre", "pos", "misto")}),
        item6_rotulo_fisico=dict(
            grupos_iguais=int((G.rotulo_fisico == "igual").sum()), linhas_iguais=int(G.n[G.rotulo_fisico == "igual"].sum()),
            grupos_conflitantes=int(len(conf)), linhas_conflitantes=int(conf.n.sum()),
            conflitantes_por_fase={k: int((conf.fase == k).sum()) for k in ("pre", "pos", "misto")},
            principais_combinacoes=pares.head(10).to_dict("records")),
        item8=dict(arquivo_grupos=os.path.basename(arq), sha256_arquivo_grupos=sha256_arquivo(arq)))

    # ------------------------------------------------------------ item 4: treino × validação
    if part == "train":
        tv = df.groupby("g")["subconj"].agg(lambda x: set(x))
        cruz = tv[tv.apply(lambda x: {"treino", "validacao"} <= x)].index
        Gc = G.loc[cruz]
        linhas_val = df[(df.g.isin(cruz)) & (df["subconj"] == "validacao")]
        n_val = int(sum(len(VA[c]) for c in range(N_CLASSES)) * 500)
        res["item4_treino_validacao"] = dict(
            grupos_com_treino_e_validacao=int(len(Gc)), linhas_validacao_nesses_grupos=int(len(linhas_val)),
            fracao_das_linhas_de_validacao=len(linhas_val) / n_val,
            por_fase={k: int((Gc.fase == k).sum()) for k in ("pre", "pos", "misto")},
            rotulo_igual=int((Gc.rotulo_fisico == "igual").sum()), rotulo_conflitante=int((Gc.rotulo_fisico == "conflitante").sum()),
            linhas_validacao_pos_falha=int((~linhas_val.pre).sum()))

    # ------------------------------------------------------------ item 9: execuções ligadas
    runs_ligados = df[df.g.isin(G.index[G.tipo != "mesma_execucao"])].groupby("run").size()
    runs_outra_classe = df[df.g.isin(cd.index)].groupby("run").size()
    res["item9_execucoes"] = dict(
        execucoes_com_vetor_igual_a_outra_execucao=int(len(runs_ligados)),
        execucoes_com_vetor_igual_a_execucao_de_outra_condicao=int(len(runs_outra_classe)),
        por_classe={int(c): int((runs_outra_classe.index // 10000 == c).sum()) for c in range(N_CLASSES)})
    if part == "test":
        linhas_rep_teste = dict(cond=np.zeros(n, bool), conf=np.zeros(n, bool))
        linhas_rep_teste["cond"][df.linha[df.g.isin(cd.index)].to_numpy()] = True
        linhas_rep_teste["conf"][df.linha[df.g.isin(conf.index)].to_numpy()] = True
        linhas_rep_teste["s"] = s
        linhas_rep_teste["f"] = f

    # ------------------------------------------------------------ item 3: sementes comuns
    n_r, n_s = int(r.max()), int(s.max())
    pos_idx = np.full((N_CLASSES, n_r + 1, n_s + 1), -1, np.int64)
    pos_idx[f, r, s] = np.arange(n)
    if (pos_idx[:, 1:, 1:] < 0).any():
        log(OUT, part, "aviso: grade (f, r, s) incompleta; item 3 usa só as posições presentes")
    ref0 = pos_idx[0, 1:, 1:]
    ref1 = pos_idx[1, 1:, 1:]
    sem = []
    for k in range(1, N_CLASSES):
        a = pos_idx[k, 1:, 1:]
        ok0 = (a >= 0) & (ref0 >= 0)
        ok1 = (a >= 0) & (ref1 >= 0)
        eq0 = np.zeros(a.shape, bool)
        eq1 = np.zeros(a.shape, bool)
        eq0[ok0] = (v[a[ok0]] == v[ref0[ok0]])
        eq1[ok1] = (v[a[ok1]] == v[ref1[ok1]]) if k != 1 else True
        pre = np.arange(1, n_s + 1) <= onset
        # primeira amostra pós-falha em que a execução k deixa de ser igual à normal (por execução)
        dif_pos = ~eq0[:, ~pre]
        primeira = np.where(dif_pos.any(1), dif_pos.argmax(1) + onset + 1, -1)
        sem.append(dict(
            falha=k,
            igual_normal_pre=float(eq0[:, pre].mean()), igual_normal_pos=float(eq0[:, ~pre].mean()),
            execucoes_pre_inteiramente_iguais_normal=int(eq0[:, pre].all(1).sum()),
            execucoes_iguais_normal_ate_o_fim=int((primeira == -1).sum()),
            mediana_amostras_pos_falha_ate_divergir=float(np.median(primeira[primeira > 0] - onset)) if (primeira > 0).any() else None,
            igual_falha1_pre=float(eq1[:, pre].mean()), igual_falha1_pos=float(eq1[:, ~pre].mean())))
    sem = pd.DataFrame(sem)
    sem.to_csv(P(f"sementes_{part}.csv"), index=False)
    res["item3_sementes"] = dict(arquivo=os.path.basename(P(f"sementes_{part}.csv")),
                                 nota="igualdade bit a bit entre a execução r da falha k e a execução r da "
                                      "operação normal (e da falha 1), na mesma amostra s")
    log(OUT, part, "item 3 (fração igual à normal, pré/pós):",
        sem[["falha", "igual_normal_pre", "igual_normal_pos"]].round(4).to_dict("records"))

    # ------------------------------------------------------------ item 7: float64
    if args.rdata:
        import pyreadr
        nomes = {"train": ["TEP_FaultFree_Training.RData", "TEP_Faulty_Training.RData"],
                 "test": ["TEP_FaultFree_Testing.RData", "TEP_Faulty_Testing.RData"]}[part]
        X64 = np.empty((n, 52), np.float64)
        ids = np.empty((n, 3), np.int64)
        i = 0
        for nome in nomes:
            dd = next(iter(pyreadr.read_r(os.path.join(args.rdata, nome)).values()))
            m = len(dd)
            ids[i:i + m] = dd[["faultNumber", "simulationRun", "sample"]].to_numpy(np.int64)
            X64[i:i + m] = dd.drop(columns=["faultNumber", "simulationRun", "sample"]).to_numpy(np.float64)
            i += m
            del dd
        alinhado = bool((ids[:, 0] == f).all() and (ids[:, 1] == r).all() and (ids[:, 2] == s).all())
        if not alinhado:
            res["item7_float64"] = "ordem do .RData difere da do cache; verificação não feita"
        else:
            v64 = void(X64[rows])
            _, inv64 = np.unique(v64, return_inverse=True)
            sub = pd.DataFrame(dict(g32=inv[rows], g64=inv64.ravel()))
            k = sub.groupby("g32").g64.nunique()
            res["item7_float64"] = dict(
                grupos_float32=int(len(k)), grupos_que_continuam_identicos_em_float64=int((k == 1).sum()),
                grupos_que_se_separam_em_float64=int((k > 1).sum()),
                linhas_em_grupos_que_se_separam=int(sub.g32.isin(k.index[k > 1]).sum()))
        del X64
    else:
        res["item7_float64"] = "não verificado (rodar com --rdata)"

    REL[part] = res
    log(OUT, part, "concluído")
    del X, v, inv, d

# ---------------------------------------------------------------- item 9: sensibilidade das métricas
T = linhas_rep_teste
mk = T["s"] > ONSET["test"]
y = T["f"][mk]
excl = {"todas": np.ones(mk.sum(), bool), "sem_repetidas_entre_condicoes": ~T["cond"][mk],
        "sem_rotulo_conflitante": ~T["conf"][mk]}
linhas_sens = []
for mdl in MODELOS:
    for sd in SEMENTES:
        arq = os.path.join(args.resultados, "predicoes", f"{mdl}_s{sd}.npy")
        if not os.path.exists(arq):
            continue
        p = np.load(arq).astype(np.int64)
        if len(p) != len(y):
            log(OUT, "aviso:", arq, "tamanho inesperado; ignorado")
            continue
        for nome, m in excl.items():
            cm = np.bincount(y[m] * N_CLASSES + p[m], minlength=N_CLASSES ** 2).reshape(N_CLASSES, N_CLASSES)
            f1, mcc = f1_mcc_de_cm(cm)
            linhas_sens.append(dict(modelo=mdl, semente=sd, subconjunto=nome, linhas=int(m.sum()), f1_macro=f1, mcc=mcc))
sens = pd.DataFrame(linhas_sens)
sens.to_csv(P("sensibilidade_metricas.csv"), index=False)
REL["item9_sensibilidade"] = dict(
    arquivo=os.path.basename(P("sensibilidade_metricas.csv")),
    linhas_pos_falha_teste=int(mk.sum()),
    linhas_pos_falha_em_grupos_entre_condicoes=int(T["cond"][mk].sum()),
    linhas_pos_falha_com_rotulo_conflitante=int(T["conf"][mk].sum()),
    nota="métricas recalculadas a partir das predições gravadas, sem novo treinamento; "
         "a convenção pós-falha é a do artigo")
if len(sens):
    piv = sens.pivot_table(index=["modelo", "semente"], columns="subconjunto", values="f1_macro")
    log(OUT, "item 9 (F1 macro):\n" + piv.round(4).to_string())

REL["metodo"] = dict(
    igualdade="bit a bit nos 52 valores float32 da linha (np.void de 208 bytes; np.unique)",
    hash_grupo="BLAKE2b-128 dos 208 bytes do vetor representativo",
    fase="pré-falha: sample <= 20 (treino) ou <= 160 (teste)",
    rotulo_fisico="faultNumber se sample > início da falha; caso contrário 0",
    tipos="mesma_execucao | mesma_condicao_execucoes_diferentes | condicoes_diferentes (faultNumber distintos)")
salvar_json(REL, P("resumo.json"))
log(OUT, "B3.1 fim; resumo em", P("resumo.json"))
