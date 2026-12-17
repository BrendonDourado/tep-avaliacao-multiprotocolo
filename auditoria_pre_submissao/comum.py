# -*- coding: utf-8 -*-
"""Funções compartilhadas pelos scripts B1–B4 (EXP-002).

Todos os scripts LEEM os resultados já existentes do protocolo unificado (PU)
e GRAVAM apenas em <resultados>/auditoria_pre_submissao/. Nenhum modelo é
treinado e nenhum arquivo original é sobrescrito.
"""
import os
import json
import time
import numpy as np

N_CLASSES = 21
ONSET = {"train": 20, "test": 160}          # falha introduzida após estas amostras
MODELOS = ["RL", "SVM", "AD", "RF", "GB", "XGB"]
SEMENTES = [42, 123, 2024]
SEMENTE_BOOTSTRAP = 2026                      # a mesma do experimento original
_CACHE = {"dir": None}


def configurar(args):
    """--cache permite usar um cache guardado fora da pasta de resultados (por ex. fora do OneDrive)"""
    _CACHE["dir"] = getattr(args, "cache", None)


def dir_cache(resultados):
    return _CACHE["dir"] or os.path.join(resultados, "cache")


def pasta_saida(resultados):
    out = os.path.join(resultados, "auditoria_pre_submissao")
    os.makedirs(out, exist_ok=True)
    return out


def log(out, *a):
    msg = time.strftime("%Y-%m-%d %H:%M:%S ") + " ".join(str(x) for x in a)
    print(msg, flush=True)
    with open(os.path.join(out, "log_auditoria.txt"), "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def carregar_ids(resultados, particao):
    """lê apenas os identificadores (f, r, s) do cache; np.load em .npz é preguiçoso,
    então a matriz X (≈2 GB no teste) não é carregada"""
    d = np.load(os.path.join(dir_cache(resultados), f"{particao}.npz"))
    return d["f"].astype(np.int64), d["r"].astype(np.int64), d["s"].astype(np.int64)


def teste_pos_falha(resultados):
    """máscara pós-falha, rótulos, índice de execução e classe de cada execução,
    exatamente como em estatistica() do experimento_unificado.py"""
    f, r, s = carregar_ids(resultados, "test")
    mk = s > ONSET["test"]
    y = np.where(s > ONSET["test"], f, 0)[mk]
    run = (f * 10000 + r)[mk]
    u, inv = np.unique(run, return_inverse=True)
    cls_run = np.zeros(len(u), np.int64)
    cls_run[inv] = f[mk]
    return dict(mk=mk, y=y, inv=inv, n_runs=len(u), cls_run=cls_run)


def carregar_predicao(resultados, modelo, semente):
    arq = os.path.join(resultados, "predicoes", f"{modelo}_s{semente}.npy")
    if not os.path.exists(arq):
        return None
    return np.load(arq).astype(np.int64)


def f1_mcc_de_cm(cm):
    """F1 macro (zero_division=0) e MCC multiclasse (Gorodkin) a partir da matriz de confusão;
    idêntica à função do experimento_unificado.py (verificada contra o scikit-learn)"""
    cm = np.asarray(cm, dtype=float)
    tp = np.diag(cm); fp = cm.sum(0) - tp; fn = cm.sum(1) - tp
    den = 2 * tp + fp + fn
    f1 = np.where(den > 0, 2 * tp / np.where(den > 0, den, 1), 0).mean()
    t = cm.sum(1); p = cm.sum(0); c = tp.sum(); s = cm.sum()
    num = c * s - (t * p).sum(); d = np.sqrt((s ** 2 - (p ** 2).sum()) * (s ** 2 - (t ** 2).sum()))
    return f1, (num / d if d > 0 else 0.0)


def grupos_por_classe(cls_run):
    return [np.where(cls_run == c)[0] for c in range(N_CLASSES)]


def reamostras(cls_run, B, semente=SEMENTE_BOOTSTRAP):
    """gera B vetores de contagem de execuções, reamostrando com reposição DENTRO de cada classe;
    as mesmas reamostras são usadas para todos os modelos e sementes (comparações pareadas)"""
    rng = np.random.default_rng(semente)
    grupos = grupos_por_classe(cls_run)
    n = len(cls_run)
    for _ in range(B):
        amostra = np.concatenate([rng.choice(g, len(g), replace=True) for g in grupos])
        yield np.bincount(amostra, minlength=n)


def salvar_json(obj, caminho):
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False, default=float)
