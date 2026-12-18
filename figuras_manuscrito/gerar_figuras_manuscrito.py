"""Figuras 1–4 do manuscrito submetido à Computers & Chemical Engineering.

Os valores do PU são lidos dos resultados originais (metricas_por_semente.csv, custos.csv,
matriz_confusao_XGB.csv). Os valores de P1, P2 e P3 vêm de valores_protocolos_individuais.csv,
que cita a fonte de cada número (artigos individuais e repositório de P3).

Uso (na raiz do repositório):
    python figuras_manuscrito/gerar_figuras_manuscrito.py --resultados resultados --saida figuras_manuscrito/saida
"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

import os, argparse
ap = argparse.ArgumentParser()
ap.add_argument("--resultados", default="resultados")
ap.add_argument("--saida", default=os.path.join("figuras_manuscrito", "saida"))
ap.add_argument("--formatos", default="png", help="lista separada por vírgulas: png,pdf,eps,tiff (pdf/eps vetoriais; tiff 600 dpi com compressão LZW)")
ap.add_argument("--individuais", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "valores_protocolos_individuais.csv"))
a = ap.parse_args()
OUT = a.saida.rstrip("/\\") + os.sep; RES = a.resultados.rstrip("/\\") + os.sep
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "savefig.dpi": 600})
plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})   # fontes TrueType embutidas (texto editável)
FORMATOS = [f.strip().lower() for f in a.formatos.split(",") if f.strip()]


def salvar(fig, nome):
    """Grava a figura em cada formato pedido; PDF e EPS são vetoriais (a Fig. 3 tem a matriz como imagem)."""
    for fmt in FORMATOS:
        arq = OUT + f"{nome}.{fmt}"
        fig.savefig(arq, bbox_inches="tight", facecolor="white")
        if fmt in ("tif", "tiff"):               # TIFF em RGB (sem canal alfa), 600 dpi, LZW
            from PIL import Image
            im = Image.open(arq).convert("RGB")
            im.save(arq, compression="tiff_lzw", dpi=(600, 600))

BLUE, GREY, ORANGE, DARK = "#1f5fa8", "#9a9a9a", "#d9822b", "#333333"

# ---------- Fig 1: run timeline and the three labelling conventions ----------
PRE = 150  # pre-fault segment drawn wider than to scale
fig, ax = plt.subplots(figsize=(7.2, 2.9))
ax.set_xlim(-330, 1060); ax.set_ylim(-0.4, 4.3); ax.axis("off")
rows = [("Physical state", "normal", "fault k"),
        ("Post-fault (P1, P2, PU)", "removed", "fault k"),
        ("Physical label (P3, PU)", "normal", "fault k"),
        ("Run label (PU; literature)", "fault k", "fault k")]
for i, (name, pre, post) in enumerate(rows):
    y = 3.4 - i * 0.95
    ax.text(-325, y + 0.3, name, va="center", ha="left", fontsize=8.5, color=DARK,
            weight="bold" if i == 0 else "normal")
    cpre = {"normal": "#cfe3f5", "removed": "white", "fault k": "#f7d2b0"}[pre]
    hatch = "////" if pre == "removed" else None
    ax.add_patch(Rectangle((115, y), PRE, 0.6, facecolor=cpre, edgecolor=DARK, lw=0.7, hatch=hatch))
    ax.add_patch(Rectangle((115 + PRE, y), 800 * 0.55, 0.6, facecolor="#f7d2b0",
                           edgecolor=DARK, lw=0.7))
    ax.text(115 + PRE / 2, y + 0.3, pre, ha="center", va="center", fontsize=8,
            bbox=dict(facecolor="white", edgecolor="none", pad=1.5) if pre == "removed" else None)
    ax.text(115 + PRE + 400 * 0.55, y + 0.3, post, ha="center", va="center", fontsize=8)
    if i == 3:
        ax.text(115 + PRE + 800 * 0.55 + 15, y + 0.3, "pre-fault samples\ncounted as fault k",
                va="center", fontsize=7.5, color=DARK)
    if i == 1:
        ax.text(115 + PRE + 800 * 0.55 + 15, y + 0.3, "fault diagnosis\nafter onset",
                va="center", fontsize=7.5, color=DARK)
    if i == 2:
        ax.text(115 + PRE + 800 * 0.55 + 15, y + 0.3, "monitoring of the\nwhole run",
                va="center", fontsize=7.5, color=DARK)
x0, x1, x2 = 115, 115 + PRE, 115 + (PRE + 800 * 0.55)
for x, lab in [(x0, "0"), (x1, "160\n(8 h, fault onset)"), (x2, "960\n(48 h)")]:
    ax.plot([x, x], [-0.05, 4.05], color=GREY, lw=0.6, ls=":")
    ax.text(x, -0.15, lab, ha="center", va="top", fontsize=7.5, color=DARK)
ax.text((x0 + x2) / 2, 4.15, "Test run of fault k (960 samples, one every 3 min)", ha="center", fontsize=8.5)
salvar(fig, "Fig1_labelling_conventions"); plt.close(fig)

# ---------- Fig 2: macro F1 by model and protocol ----------
models = ["XGBoost", "Gradient boosting", "Random Forest", "Decision tree", "Logistic regression", "SVM"]
ORDEM = ["XGB", "GB", "RF", "AD", "RL", "SVM"]
ind = pd.read_csv(a.individuais)
pu = pd.read_csv(RES + "metricas_por_semente.csv")
pu = pu[pu.convencao == "pos_falha"].groupby("modelo")["f1_macro"].mean()
f1 = {p: [float(ind[(ind.protocolo == p) & (ind.modelo == m)].f1_macro.iloc[0]) for m in ORDEM] for p in ("P1", "P2", "P3")}
f1["PU"] = [float(pu[m]) for m in ORDEM]
mk = {"P1": ("s", "#6b6b6b"), "P2": ("^", "#9a9a9a"), "P3": ("D", "#5b8fc9"), "PU": ("o", BLUE)}
fig, ax = plt.subplots(figsize=(6.0, 3.0))
ys = np.arange(len(models))[::-1]
for j, m in enumerate(models):
    vals = [f1[p][j] for p in f1]
    ax.plot([min(vals), max(vals)], [ys[j]] * 2, color="#d0d0d0", lw=3, zorder=1, solid_capstyle="round")
    ax.text(max(vals) + 0.008, ys[j], f"{min(vals):.3f}–{max(vals):.3f}", va="center", fontsize=7.5, color=DARK)
for p, (s, c) in mk.items():
    ax.scatter(f1[p], ys, marker=s, s=34 if p != "PU" else 44, color=c, label=p, zorder=3, edgecolor="white", lw=0.5)
ax.axhline(1.5, color=GREY, lw=0.6, ls="--")
ax.set_yticks(ys); ax.set_yticklabels(models)
ax.set_xlim(0.40, 0.90); ax.set_xlabel("Macro F1 on the test set")
ax.grid(axis="x", color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
ax.legend(ncol=4, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=8)
salvar(fig, "Fig2_macroF1_by_protocol"); plt.close(fig)

# ---------- Fig 3: confusion matrix, XGBoost, PU ----------
cm = pd.read_csv(RES + "matriz_confusao_XGB.csv", sep=";", header=None).values.astype(float)
fig, ax = plt.subplots(figsize=(6.4, 5.7))
im = ax.imshow(cm, cmap="Blues", vmin=0, vmax=1)
n = cm.shape[0]
for i in range(n):
    for j in range(n):
        v = cm[i, j]
        if v >= 0.05:
            ax.text(j, i, f"{v:.2f}".lstrip("0") if v < 1 else "1", ha="center", va="center", fontsize=5.6,
                    color="white" if v > 0.55 else DARK)
ax.set_xticks(range(n)); ax.set_yticks(range(n))
ax.set_xticklabels(range(n), fontsize=7); ax.set_yticklabels(range(n), fontsize=7)
ax.set_xlabel("Predicted class"); ax.set_ylabel("True class")
for s in ax.spines.values(): s.set_visible(True); s.set_linewidth(0.6)
blk = [0, 3, 9, 15]
for i in blk:
    for j in blk:
        ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, edgecolor=ORANGE, lw=1.4))
cb = fig.colorbar(im, ax=ax, fraction=0.045, pad=0.02); cb.set_label("Row-normalized proportion")
salvar(fig, "Fig3_confusion_XGBoost_PU"); plt.close(fig)

# ---------- Fig 4: Pareto, macro F1 vs amortized inference time ----------
abbr = ["XGB", "GB", "RF", "DT", "LR", "SVM"]
cu = pd.read_csv(RES + "custos.csv").groupby("modelo")["us_por_amostra"].mean()
inf = {p: [float(ind[(ind.protocolo == p) & (ind.modelo == m)].inferencia_us_por_amostra.iloc[0]) for m in ORDEM] for p in ("P1", "P2", "P3")}
inf["PU"] = [float(cu[m]) for m in ORDEM]
hw = {"P1": "P1 · Ryzen 7 5700X", "P2": "P2 · Apple M4", "P3": "P3 · Apple M3", "PU": "PU · Ryzen 7 5700X"}
fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.9), sharey=True)
for ax, p in zip(axs, ["P1", "P2", "P3", "PU"]):
    t, f = np.array(inf[p]), np.array(f1[p])
    nd = [not any((t[k] <= t[i] and f[k] >= f[i]) and (t[k] < t[i] or f[k] > f[i]) for k in range(6)) for i in range(6)]
    idx = sorted([i for i in range(6) if nd[i]], key=lambda i: t[i])
    ax.plot(t[idx], f[idx], color=BLUE, lw=1.4, alpha=0.6, zorder=1)
    for i in range(6):
        ax.scatter(t[i], f[i], s=26, color=BLUE if nd[i] else GREY, zorder=3)
        off = {"XGB": (6, 2), "GB": (6, -9), "RF": (6, -9), "DT": (6, -2), "LR": (6, -10), "SVM": (6, 5)}[abbr[i]]
        if p == "P2" and abbr[i] in ("LR", "SVM"): off = (6, 0)
        ax.annotate(abbr[i], (t[i], f[i]), xytext=off, textcoords="offset points", fontsize=7,
                    color=BLUE if nd[i] else "#666666", weight="bold" if nd[i] else "normal")
    ax.set_xscale("log"); ax.set_xlim(0.05, 300); ax.set_ylim(0.40, 0.86)
    ax.set_title(hw[p], fontsize=8)
    ax.set_xticks([0.1, 1, 10, 100]); ax.set_xticklabels(["0.1", "1", "10", "100"]); ax.grid(color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
axs[0].set_ylabel("Macro F1")
fig.supxlabel("Amortized inference time per sample (µs, log scale)", fontsize=8.5, y=0.02)
fig.tight_layout()
salvar(fig, "Fig4_pareto_F1_inference"); plt.close(fig)
print("ok")
