# Gera Supplementary_Material.docx (S1 e S2) a partir de S2_data/. Requer python-docx.
import pandas as pd
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "S2_data") + os.sep
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
for s in doc.sections:
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.2)

def H(t, l=1): doc.add_heading(t, level=l)
def P(t, bold_prefix=None):
    p = doc.add_paragraph()
    if bold_prefix: p.add_run(bold_prefix).bold = True
    p.add_run(t); return p
def T(cols, rows, size=8.5, caption=None):
    if caption: P(caption).runs[0].italic = True
    t = doc.add_table(rows=1, cols=len(cols)); t.style = "Table Grid"
    for i, c in enumerate(cols):
        t.rows[0].cells[i].text = c
    for r in rows:
        cells = t.add_row().cells
        for i, v in enumerate(r): cells[i].text = str(v)
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for run in p.runs: run.font.size = Pt(size)
    for c in t.rows[0].cells:
        for run in c.paragraphs[0].runs: run.bold = True
    doc.add_paragraph()

t = doc.add_heading("Supplementary Material", 0)
P("Predictive performance and computational cost of classical machine learning for fault diagnosis in the Tennessee Eastman process: a multi-protocol evaluation")
P("Anderson Ricardo de Freitas Rocha, André Felipe Stival Bernardo, Brendon Evangelista Dourado dos Santos, Clarimar José Coelho")

# ------------------------------------------------------------------ S1
H("S1. The thirteen studies of Table 1")
P("This supplement lists the studies analysed in the Introduction, the search stage in which each was found, and the assessment of each criterion of Table 1. Each criterion was assessed by literal search of the full text of each study; the original audit, with the quoted passages, is in the repository of protocol P3 (https://github.com/ricardoarfr/MEI0028-modelagem-e-simulacao, folder revisao_bibliografica, files 05-TABELA-COMPARABILIDADE.md and 06-BUSCA-DIRIGIDA-RIETH.md).")
H("Search strategy", 2)
P("Stage 1 – studies using the same dataset. OpenAlex was searched in full text for markers specific to the dataset of Rieth et al. (2017): its registry code 6C3JR1 and the field names simulationRun, faultNumber and TEP_Faulty_Training. The search returned 101 works citing the dataset and 31 citing the paper that describes it; five of them apply classical machine learning to the dataset.")
P("Stage 2 – sample of recent studies. Crossref, OpenAlex and Semantic Scholar were searched for 2021–2026 works combining the process name with the evaluated methods (decision tree, Random Forest, gradient boosting, XGBoost, SVM, logistic regression and multiclass fault classification). Of fifteen works located, eight were read in full and included. Stage 2 is a sample, not a systematic review.")
P("Only works with accessible full text were considered. DOIs were checked in Crossref.")
P("Note on Khan et al. (2026): this study was retrieved in stage 1 of the P3 audit, but its published text does not cite Rieth et al. (2017), does not contain the dataset markers and describes 22 operating conditions (normal operation and 21 fault modes), whereas the dataset of Rieth et al. has 20 faults. It splits the data by run and labels the files FaultFree and Faulty, consistent with that dataset, but its use of the dataset could not be confirmed. The assessment of the Table 1 criteria does not depend on the dataset version.")
H("Studies and criteria", 2)
P("Legend: Y = meets the criterion; N = does not; B = borderline.")
S1 = [
 ("1", "Peter et al. (2024)", "ML4CCE Workshop, ECML PKDD", "no DOI (workshop proceedings)", "1", "N", "N", "N", "N"),
 ("2", "Sokolov, Pyatnitsky and Alabugin (2019)", "FME Transactions 47(4)", "10.5937/fmet1904782s", "1", "N", "N", "N", "N"),
 ("3", "Çancıoğlu, Şahin and İşler (2021)", "European Journal of Science and Technology", "10.31590/ejosat.952761", "1", "N (random split)", "N", "N", "N"),
 ("4", "Miraliakbar and Jiang (2024)", "Systems and Control Transactions 3", "10.69997/sct.184473", "1", "N (10-fold over samples)", "N", "N", "N"),
 ("5", "Khan et al. (2026)", "Scientific Reports 16, 17488", "10.1038/s41598-026-48227-6", "1", "Y", "B", "N", "N (proposed model only)"),
 ("6", "Koçak et al. (2026)", "Processes 14(16), 2569", "10.3390/pr14162569", "2", "Y", "Y", "N", "N (XGBoost only)"),
 ("7", "Lyu et al. (2026)", "ChemRxiv (preprint, not peer reviewed)", "10.26434/chemrxiv.10001628/v1", "2", "Y", "Y", "N", "N (training time of all models, hardware not declared)"),
 ("8", "Avanashilingam and Pandiyath Velayudhan (2026)", "PHM Society Asia-Pacific Conference 5(1)", "10.36001/phmap.2025.v5i1.4633", "2", "Y", "N", "N", "N"),
 ("9", "Li et al. (2026)", "Scientific Reports 16, 19405", "10.1038/s41598-026-49874-5", "2", "N", "Y", "N", "N"),
 ("10", "Zhang et al. (2021)", "Sensors 21(20), 6715", "10.3390/s21206715", "2", "N", "N", "N", "N"),
 ("11", "Hu et al. (2022)", "Energies 15(9), 3198", "10.3390/en15093198", "2", "N", "N", "N", "N"),
 ("12", "Xu et al. (2022)", "Applied Sciences 12(17), 8868", "10.3390/app12178868", "2", "N", "N", "N", "N"),
 ("13", "Márquez-Vera et al. (2026)", "Algorithms 19(6), 485", "10.3390/a19060485", "2", "N", "N", "N", "N")]
T(["#", "Study", "Venue", "DOI", "Stage", "Run-level split declared", "Pre-fault test label declared", "MCC", "Cost for all families (inference and memory, same hardware)"], S1, 7.5)
H("Fifth criterion: RF, SVM or logistic regression under run-level split in multiclass classification (0/13)", 2)
P("The criterion requires, simultaneously, (i) a declared run-level split, (ii) a multiclass task and (iii) reported values for Random Forest, SVM or logistic regression. The nine studies without run-level split fail (i). The four with run-level split fail (ii) or (iii):")
T(["Study", "Task", "Models with reported values", "Why the criterion is not met"], [
 ("Khan et al. (2026)", "binary (normal versus all faults pooled)", "proposed CRNN; LR, SVM, RF, LightGBM, LSTM and CNN-LSTM as baselines", "has the models and the run-level split, but the task is not multiclass"),
 ("Koçak et al. (2026)", "multiclass, 21 conditions", "XGBoost", "states that XGBoost outperformed RF and SVM without reporting their values"),
 ("Lyu et al. (2026)", "multiclass, 18 classes (faults 3, 9 and 15 excluded)", "XGBoost and six deep architectures", "does not evaluate RF, SVM or logistic regression"),
 ("Avanashilingam and Pandiyath Velayudhan (2026)", "multiclass, 21 classes", "LightGBM", "does not evaluate RF, SVM or logistic regression")], 8)
P("Totals (Table 1): run-level split 4/13; pre-fault label declared 3/13 (4/13 if the borderline case of Khan et al. is accepted); MCC 0/13; inference cost and memory for all families on the same hardware 0/13 (three studies report partial cost: Lyu, Koçak and Khan); RF, SVM or logistic regression under run-level split in multiclass classification 0/13.")
P("Pre-fault label criterion: counted only when the text states the label assigned to, or the exclusion of, the test samples recorded before fault onset. Stating that “the first 160 samples are normal” does not count.")

# ------------------------------------------------------------------ S2
doc.add_page_break()
H("S2. Repeated feature vectors, shared simulator seeds and grouped bootstrap (unified protocol)")
P("All analyses in this supplement read the stored cache, split manifest and predictions of the unified protocol (PU); no model was retrained and no original result was modified. Script: auditoria_pre_submissao/b3_1_repeticoes.py; outputs: resultados/auditoria_pre_submissao/b3_1_* in the repository. Before any analysis, the script reproduced the stored post-fault macro F1 and MCC of every model and seed (maximum difference 5.6 × 10⁻¹⁷) and the stored run-level vote (difference 0).")
H("S2.1 Method", 2)
P("Two rows are considered identical when their 52 process variables are bitwise equal in the single-precision (float32) representation used by the models (each row read as a 208-byte block and grouped with numpy.unique). Identity was not re-checked in double precision. Each group of identical rows is identified by a 128-bit BLAKE2b hash of its vector; the group tables are in the repository (b3_1_grupos_train.csv.gz, SHA-256 46eae87a4b767b03d88216623f3d9911c4e9a0ebc764f9873cb63e06818bb467; b3_1_grupos_test.csv.gz, SHA-256 38b1a3ce809e4bee5f756cb4f7549df92c69b7c1b05cdbc22fe39fc03e0c2826). Pre-fault samples are those with sample ≤ 20 (training) or ≤ 160 (test); the physical label is the fault number after onset and 0 before it.")
H("S2.2 Origin of the repetitions", 2)
P("In the training data (5.25 million rows) there are 37,078 groups of identical vectors (310,801 rows); in the test data (10.08 million rows), 123,613 groups (1,807,705 rows). No key (faultNumber, simulationRun, sample) is duplicated, and no vector is shared between training and test. Every group spanning different conditions has the same simulationRun and the same sample (34,810 of 34,810 training groups; 102,264 of 102,264 test groups). No group spans different runs of the same condition. The remaining groups are consecutive samples within a single run.")
P("A direct comparison of run r of each fault with run r of normal operation, sample by sample, shows that the 20 faulty runs are bitwise identical to the normal run with the same simulationRun in 100% of the pre-fault samples, in all 500 runs and in both partitions. After onset, faults 1–7, 14, 15 and 19 diverge at the first post-onset sample; faults 8–13, 16–18 and 20 remain identical to the normal run for a few samples, until the fault becomes visible in the measured variables (Table S2.1). Runs of different conditions with the same simulationRun therefore share the random number generator state of the simulator.")
t5 = pd.read_csv(D + "S2_table1_shared_seeds_test.csv"); t5r = pd.read_csv(D + "S2_table1_shared_seeds_training.csv")
rows = []
for (_, a), (_, b) in zip(t5r.iterrows(), t5.iterrows()):
    rows.append((int(a.fault), f"{a.share_identical_to_normal_pre_fault:.3f} / {b.share_identical_to_normal_pre_fault:.3f}",
                 f"{100*a.share_identical_to_normal_post_fault:.2f} / {100*b.share_identical_to_normal_post_fault:.2f}",
                 f"{a.median_post_onset_samples_until_divergence:.0f} / {b.median_post_onset_samples_until_divergence:.0f}"))
T(["Fault", "Share of pre-fault samples identical to normal (training / test)", "Post-fault samples identical to normal, % (training / test)", "Median post-onset samples until divergence (training / test)"], rows, 8,
  "Table S2.1. Comparison of run r of each fault with run r of normal operation (same simulationRun, same sample).")
H("S2.3 Labels, training–validation overlap and conflicting samples", 2)
P("Pre-fault repeated groups always carry the same physical label (normal). Post-fault groups spanning different conditions always carry conflicting physical labels: 24,810 groups (96,265 rows) in training and 22,264 groups (85,007 rows) in test; the most frequent combinations involve normal operation and faults 18, 17 and 20. In the post-fault test convention, 85,007 of 8,400,000 samples (1.0%) belong to such groups. They cannot be separated by any classifier that uses only the 52 instantaneous variables.")
P("Because the split manifest shuffled the runs of each class separately, 498 of the 500 simulationRun values fall in training for some classes and in validation for others. Consequently, 22,737 groups contain both training and validation rows, involving 60,681 validation rows (5.8% of the validation set): 9,960 pre-fault groups with equal labels and 12,777 post-fault groups with conflicting labels. Hyperparameter selection may therefore have been optimistic; the extent was not measured, because measuring it requires retraining.")
s4 = pd.read_csv(D + "S2_table2_sensitivity_conflicting_samples.csv")
pv = s4.pivot_table(index=["model", "seed"], columns="subset", values=["macro_f1", "mcc"])
rows = []
for (m, sd), r in pv.iterrows():
    a, b = r[("macro_f1", "all post-fault samples")], r[("macro_f1", "without conflicting-label samples")]
    c, d = r[("mcc", "all post-fault samples")], r[("mcc", "without conflicting-label samples")]
    rows.append((m, sd, f"{a:.4f}", f"{b:.4f}", f"{b - a:+.4f}", f"{c:.4f}", f"{d:.4f}", f"{d - c:+.4f}"))
T(["Model", "Seed", "Macro F1, all", "Macro F1, without conflicting", "Δ", "MCC, all", "MCC, without conflicting", "Δ"], rows, 8,
  "Table S2.2. Post-fault metrics recalculated from the stored predictions, with and without the 1.0% of test samples that carry conflicting labels (the subset 'without samples repeated across conditions' is identical, because every post-fault cross-condition group has conflicting labels).")
P("Excluding these samples changed macro F1 by +0.0020 to +0.0045 and MCC by +0.0027 to +0.0078, without changing the ranking of the models. The repetitions do not explain the confusion block of normal operation and faults 3, 9 and 15: faults 3 and 15 diverge from the normal run at the first post-onset sample, and only 0.7% of the post-fault test samples of fault 9 coincide with normal samples.")
H("S2.4 Bootstrap grouped by simulationRun", 2)
P("The run-level bootstrap of the PU (main text) resamples runs within each class and treats runs of different conditions as independent. As a sensitivity analysis, each replicate here draws the 500 simulationRun values with replacement and takes the 21 runs (one per condition) of each drawn value together (B = 1000, seed 2026, percentile intervals, same procedure for all models and seeds). The analysis applies to the PU only; the rank tests (Friedman, Wilcoxon–Holm) and the statistical analyses of P1, P2 and P3 were not repeated with grouping by simulationRun.")
f = lambda x: f"{x:.4f}"
t1 = pd.read_csv(D + "S2_table3_models_CI.csv")
T(["Model", "Macro F1 (mean of 3 seeds)", "95% CI, class-stratified", "95% CI, grouped", "MCC (mean)", "95% CI, class-stratified", "95% CI, grouped"],
  [(r.model, f(r.macro_f1_mean), f"[{f(r.macro_f1_ci_class_stratified_low)}, {f(r.macro_f1_ci_class_stratified_high)}]", f"[{f(r.macro_f1_ci_grouped_low)}, {f(r.macro_f1_ci_grouped_high)}]",
    f(r.mcc_mean), f"[{f(r.mcc_ci_class_stratified_low)}, {f(r.mcc_ci_class_stratified_high)}]", f"[{f(r.mcc_ci_grouped_low)}, {f(r.mcc_ci_grouped_high)}]") for r in t1.itertuples()], 8,
  "Table S2.3. Post-fault macro F1 and MCC of the PU (mean of three seeds) with class-stratified and grouped 95% intervals.")
t2 = pd.read_csv(D + "S2_table4_pairwise_differences_CI.csv")
T(["Comparison", "Δ macro F1", "95% CI, class-stratified", "95% CI, grouped", "Δ MCC", "95% CI, class-stratified", "95% CI, grouped"],
  [(r.comparison, f(r.macro_f1_diff), f"[{f(r.macro_f1_ci_class_stratified_low)}, {f(r.macro_f1_ci_class_stratified_high)}]", f"[{f(r.macro_f1_ci_grouped_low)}, {f(r.macro_f1_ci_grouped_high)}]",
    f(r.mcc_diff), f"[{f(r.mcc_ci_class_stratified_low)}, {f(r.mcc_ci_class_stratified_high)}]", f"[{f(r.mcc_ci_grouped_low)}, {f(r.mcc_ci_grouped_high)}]") for r in t2.itertuples()], 7.5,
  "Table S2.4. The 15 paired differences between models (mean of three seeds), with class-stratified and grouped 95% intervals.")
t3 = pd.read_csv(D + "S2_table5_runlevel_vote_RF_minus_XGB.csv")
T(["Seed", "Random Forest − XGBoost (run-level macro F1)", "95% CI, class-stratified", "95% CI, grouped"],
  [(r.seed, f(r.rf_minus_xgb), f"[{f(r.ci_class_stratified_low)}, {f(r.ci_class_stratified_high)}]", f"[{f(r.ci_grouped_low)}, {f(r.ci_grouped_high)}]") for r in t3.itertuples()], 8.5,
  "Table S2.5. Run-level majority vote: difference between Random Forest and XGBoost.")
P("The interval bounds changed by at most 0.0002 for models and pairwise differences and by at most 0.0004 for the run-level vote. All 15 pairwise differences excluded zero in both metrics under both procedures, and Random Forest exceeded XGBoost in the run-level vote in all 1,000 grouped replicates. The intervals remain conditional on the trained models and do not include the variability of new training sets.")
P("Data files: S2_table3_models_CI.csv, S2_table4_pairwise_differences_CI.csv, S2_table5_runlevel_vote_RF_minus_XGB.csv, S2_table2_sensitivity_conflicting_samples.csv, S2_table1_shared_seeds_training.csv and S2_table1_shared_seeds_test.csv (full precision).")
doc.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Supplementary_Material.docx"))
print("ok")
