# -*- coding: utf-8 -*-
"""B2: integridade dos dados de entrada e do manifesto de divisão.

1. SHA-256 completo dos quatro arquivos .RData originais (Rieth et al., 2017).
2. Verificação do hash do manifesto_divisao.json.
3. Consistência do manifesto com o cache de treino (400/100 execuções por classe, sem interseção).

Procedimento de serialização do manifesto (o mesmo de preparar_dados(), linhas 151–159):
    man = {"semente": 42, "treino": {c: [...]}, "validacao": {c: [...]}}   # c = int 0..20
    sha256( json.dumps(man, sort_keys=True).encode("utf-8") )
Atenção: o hash foi calculado com as chaves de classe como INTEIROS. Ao reler o JSON,
as chaves viram texto ("0", "1", "10", ...) e sort_keys passa a ordená-las de outra forma;
por isso a verificação converte as chaves de volta para int antes de recalcular.

Uso (na pasta "Base de dados"):
    python auditoria_pre_submissao/b2_integridade.py --dados . --resultados resultados
"""
import os
import json
import hashlib
import argparse
import numpy as np
from comum import configurar, dir_cache, N_CLASSES, pasta_saida, log, carregar_ids, salvar_json

ARQUIVOS = ["TEP_FaultFree_Training.RData", "TEP_Faulty_Training.RData",
            "TEP_FaultFree_Testing.RData", "TEP_Faulty_Testing.RData"]

ap = argparse.ArgumentParser()
ap.add_argument("--dados", default=".")
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--cache", default=None, help="pasta do cache (padrão: <resultados>/cache)")
args = ap.parse_args()
configurar(args)
OUT = pasta_saida(args.resultados)
log(OUT, "B2 início")


def sha256_arquivo(caminho, bloco=8 * 2 ** 20):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for parte in iter(lambda: f.read(bloco), b""):
            h.update(parte)
    return h.hexdigest()


def hash_manifesto(man):
    """recalcula o hash pelo procedimento original (chaves de classe inteiras)"""
    base = {"semente": man["semente"],
            "treino": {int(k): v for k, v in man["treino"].items()},
            "validacao": {int(k): v for k, v in man["validacao"].items()}}
    return hashlib.sha256(json.dumps(base, sort_keys=True).encode()).hexdigest()


rel = {"arquivos_rdata": {}, "manifesto": {}, "consistencia_cache": {}}
for nome in ARQUIVOS:
    c = os.path.join(args.dados, nome)
    if os.path.exists(c):
        rel["arquivos_rdata"][nome] = dict(sha256=sha256_arquivo(c), bytes=os.path.getsize(c))
        log(OUT, f"  {nome}: {rel['arquivos_rdata'][nome]['sha256']}")
    else:
        rel["arquivos_rdata"][nome] = dict(erro="arquivo não encontrado")
        log(OUT, f"  {nome}: NÃO ENCONTRADO")

man = json.load(open(os.path.join(args.resultados, "manifesto_divisao.json"), encoding="utf-8"))
gravado = man.pop("sha256", None)
recalc = hash_manifesto(man)
ingenuo = hashlib.sha256(json.dumps(man, sort_keys=True).encode()).hexdigest()
rel["manifesto"] = dict(sha256_gravado=gravado, sha256_recalculado=recalc, confere=(gravado == recalc),
                        sha256_recalculo_ingenuo_chaves_texto=ingenuo,
                        procedimento="sha256(json.dumps(manifesto_com_chaves_int, sort_keys=True).encode('utf-8'))")
log(OUT, f"  manifesto: gravado {gravado[:16]}…, recalculado {recalc[:16]}…, confere = {gravado == recalc}")

# consistência com o cache de treino
f, r, _ = carregar_ids(args.resultados, "train")
problemas = []
for c in range(N_CLASSES):
    disp = set(np.unique(r[f == c]).tolist())
    tr, va = set(man["treino"][str(c)]), set(man["validacao"][str(c)])
    if tr & va: problemas.append(f"classe {c}: interseção treino/validação")
    if not (tr | va) <= disp: problemas.append(f"classe {c}: execução do manifesto ausente no cache")
    if len(tr) != 400 or len(va) != 100: problemas.append(f"classe {c}: {len(tr)}/{len(va)} execuções")
linhas_tr = int(sum(np.isin(r[f == c], man["treino"][str(c)]).sum() for c in range(N_CLASSES)))
linhas_va = int(sum(np.isin(r[f == c], man["validacao"][str(c)]).sum() for c in range(N_CLASSES)))
rel["consistencia_cache"] = dict(problemas=problemas, linhas_treino=linhas_tr, linhas_validacao=linhas_va,
                                 linhas_total_cache=int(len(f)))
log(OUT, f"  consistência: {len(problemas)} problema(s); treino {linhas_tr:,} + validação {linhas_va:,} linhas")

salvar_json(rel, os.path.join(OUT, "b2_integridade.json"))
log(OUT, "B2 concluído")
