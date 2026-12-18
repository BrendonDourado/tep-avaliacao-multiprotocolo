# Multi-protocol evaluation of classical machine learning for fault diagnosis in the Tennessee Eastman process

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25389443.svg)](https://doi.org/10.5281/zenodo.25389443)

Code, split manifest, results and pre-submission audits for the manuscript:

> Rocha, A.R.F., Bernardo, A.F.S., Santos, B.E.D., Coelho, C.J. *Predictive performance and computational cost of classical machine learning for fault diagnosis in the Tennessee Eastman process: a multi-protocol evaluation.* Manuscript submitted to *Computers & Chemical Engineering*.

Portuguese version: [README.pt.md](README.pt.md). The internal review documents in `docs/revisao_pre_submissao/` are in Portuguese; their scientific content is summarized below.

> **Branches.** The pre-review state is preserved on `main` and in tag `v1.0-pre-revisao`. Branch `revisao-pre-submissao` adds the pre-submission corrections, audits and documentation. The scientific changelog (in Portuguese) is `docs/revisao_pre_submissao/CHANGELOG_CIENTIFICO.md`.

## What the study does

Six classical classifiers (logistic regression, linear SVM, decision tree, Random Forest, histogram gradient boosting, XGBoost) are compared for 21-class TEP fault diagnosis. The comparison uses three independently implemented protocols (P1, P2, P3) and the unified protocol (PU) contained in this repository. The PU:
- splits by complete simulation run (400 training and 100 validation runs per class, seed 42);
- trains on 5.25 million samples with three seeds (42, 123, 2024);
- evaluates one set of test predictions under three pre-fault labelling conventions;
- includes two configuration ablations.

## Contents

| Path | Content |
| --- | --- |
| `experimento_unificado.py` | Unified protocol: data preparation, hyperparameter search, final training, statistics, splitting-unit pilot, figures and ablations. **See "Code version" below.** |
| `requirements.txt` | Dependencies; the versions recorded during the run are pinned |
| `resultados/manifesto_divisao.json` | Training and validation runs per class (seed 42) and SHA-256 fingerprint |
| `resultados/config_congelada.json` | Configurations frozen on validation before testing |
| `resultados/busca_hiperparametros.csv` | Full grid evaluated on validation |
| `resultados/metricas_*.csv` | Macro F1, MCC and accuracies by model, seed and labelling convention; per-class metrics |
| `resultados/bootstrap_*.csv`, `friedman.json`, `wilcoxon_holm.csv` | Run-level statistical inference (seed-42 predictions) |
| `resultados/custos.csv` | Training and inference time, model size and maximum memory increase (see "Units") |
| `resultados/voto_majoritario.csv`, `piloto_*.csv` | Run-level evaluation (seed 42) and splitting-unit pilot |
| `resultados/ablacao.csv` | Ablations (Random Forest with maximum depth 30; gradient boosting without early stopping, 200 iterations) |
| `resultados/ambiente.json` | Hardware and library versions |
| `resultados/log.txt` | Execution log (times only; dates come from file timestamps) |
| `auditoria_pre_submissao/` | Pre-submission audit scripts B1–B4 and B3.1 (read-only with respect to the original results) |
| `resultados/auditoria_pre_submissao/` | Outputs of B1–B4 and B3.1 and their log |
| `figuras_manuscrito/` | Script and input values for Figures 1–4 |
| `material_suplementar/` | Supplementary Material S1 (Portuguese source, `S1_trabalhos_tabela1.md`), S2 data tables (`S2_data/`) and the scripts that build `Supplementary_Material.docx` (S1 in English and S2) |

Not included: the dataset, the data cache (`resultados/cache/`), the stored predictions (`resultados/predicoes/`) and the trained models (`resultados/modelos/`; the Random Forest file alone is 5.1 GiB). They are excluded by `.gitignore`.

## Data

Download the four `.RData` files of Rieth et al. (2017) from the Harvard Dataverse: https://doi.org/10.7910/DVN/6C3JR1. SHA-256 of the copies used (checked by script B2 on 17 Dec 2026; `resultados/auditoria_pre_submissao/b2_integridade.json`):

| File | SHA-256 | Bytes |
| --- | --- | --- |
| TEP_FaultFree_Training.RData | `12d1055b852763fac09ef36bd7c9612a800c8bf7b6f75f344d12119206f9e940` | 24,678,017 |
| TEP_Faulty_Training.RData | `058df8bd90c5f575f44d2f6085bdd3bc3662e3e9cc25a50e34af42be3748952b` | 494,063,194 |
| TEP_FaultFree_Testing.RData | `4f45afafa469793eeb7203fb9ed10ed0b1724c73c9c95537f15a0889ade0ebd4` | 47,327,663 |
| TEP_Faulty_Testing.RData | `c2f1aabc77498efda4d5f9ad81ecc829e2fcd98752b84cf5b2a06558cabacc36` | 836,882,037 |

## Code version (read before reproducing)

- **The exact version of the script used in the main run (9–10 Nov 2026) was not preserved.** The file in this repository was modified on 11 Nov 2026 to add the `ablacao` stage and later received the documentation fixes of the pre-submission review. It must **not** be treated as the original version.
- Known differences from the main run:
  - **SVM.** The stored models have `max_iter=50` and converged after 30 epochs. The 11 Nov version had 200; this version restores 50, the value read from the stored models. Because training stopped before either limit, the difference does not change the result.
  - **`custos.csv` and the post-fault mask.** An earlier version of the script (from the start of the project) also differs in how it writes `custos.csv` and the post-fault mask. It is not known which of the two forms was executed. The two masks are logically equivalent, and `custos.csv` holds the 18 expected rows (6 models × 3 seeds) without duplicates.
- **Equivalence.** Because the executed version was not preserved, its equivalence to the published version cannot be fully verified. The results in the manuscript were checked against the stored artefacts of the run (models, predictions, frozen configurations, metrics and log); they were not regenerated with this script.
- **Added checks.** This version adds checks that do not enter the computation of the metrics:
  - verification of the manifest SHA-256;
  - a cache-compatibility check that refuses a `--rapido` or `--sintetico` cache in a full run.

## Split-manifest fingerprint (SHA-256)

`8fa78e209c2fc800e98a5c4a9faa8d2766c25795d99a8a57ed879e13dd03bb67`

```python
man = {"semente": 42, "treino": {c: [...]}, "validacao": {c: [...]}}   # c = class as int (0..20)
sha256(json.dumps(man, sort_keys=True).encode("utf-8"))
```

When `manifesto_divisao.json` is read back, the class keys become strings ("0", "1", "10", …) and `sort_keys` changes their order. Convert them to `int` before recomputing, as `hash_manifesto()` and script B2 do. The synthetic test mode (`--sintetico --rapido`) produces another manifest, with hash `091129ecf5aab406…`; that value does **not** correspond to the experiment.

## Units

- **Model size and memory** in `custos.csv` are in **MiB** (2²⁰ bytes), although the columns are named `tamanho_mb` and `pico_mem_*_mb`.
- **`pico_mem_treino_mb`** is the **largest increase** of the process RSS during fitting, sampled every 50 ms, relative to the RSS before fitting (which already includes ≈3.5 GiB of loaded data). It is not the absolute peak.

## How to reproduce

```
pip install -r requirements.txt
python experimento_unificado.py --etapa tudo --dados <folder with the .RData files>
python experimento_unificado.py --etapa ablacao --dados <folder with the .RData files>
python figuras_manuscrito/gerar_figuras_manuscrito.py --resultados resultados
```

**Quick test (minutes).** Run `python experimento_unificado.py --etapa tudo --rapido --sintetico --saida teste_rapido`. Always use a separate `--saida`: the cache check refuses to mix modes.

**Environment of the main run.**
- AMD Ryzen 7 5700X (8 cores), 32 GB RAM, Windows 11;
- Python 3.14.5, numpy 2.4.6, pandas 3.0.3, scikit-learn 1.9.1, XGBoost 3.4.1;
- thread limit of 8 for all models (the scikit-learn decision tree is sequential);
- the full experiment took about 12 hours.

**Unrecorded versions.** The versions of scipy, pyreadr, psutil, joblib and matplotlib were not recorded and are therefore not pinned.

### Pre-submission audits (no retraining)

From the folder that contains `resultados/` and the `.RData` files:

```
python auditoria_pre_submissao/b1_voto_majoritario.py --resultados resultados
python auditoria_pre_submissao/b2_integridade.py --dados . --resultados resultados
python auditoria_pre_submissao/b3_auditoria_dados.py --resultados resultados
python auditoria_pre_submissao/b4_ic_media_sementes.py --resultados resultados
python auditoria_pre_submissao/b3_1_repeticoes.py --resultados resultados   # after B1 and B4
python material_suplementar/build_s2_data.py resultados/auditoria_pre_submissao material_suplementar/S2_data
python material_suplementar/build_sup.py
```

These scripts read the stored cache, manifest and predictions, and write only to `resultados/auditoria_pre_submissao/`. B3.1 stops with an error if any stored prediction has an unexpected length, or if it does not reproduce `metricas_por_semente.csv` and the B1 vote.

## Audit results

| Audit | Result |
| --- | --- |
| **B1 – run-level majority vote, three seeds** | Run-level macro F1: Random Forest 0.883 ± 0.001; XGBoost 0.862 ± 0.001; gradient boosting 0.860 ± 0.001; decision tree 0.850 ± 0.001. Random Forest − XGBoost: 0.021 (95% CI 0.018–0.023) for the three-seed mean. Ties go to the lowest class index among the tied classes; counting ties as errors changes macro F1 by at most 0.002. |
| **B2 – integrity** | SHA-256 of the four data files (table above); manifest fingerprint verified; cache consistent (4,200,000 training and 1,050,000 validation rows). |
| **B3 – data** | No duplicated (faultNumber, simulationRun, sample) key. Identical feature vectors occur within runs and across conditions, never across runs of the same condition. No vector is shared between training and test. Class distribution as expected. |
| **B3.1 – origin of the repetitions** | See below. |
| **B4 – CI of the three-seed mean** | Table 6 of the manuscript and `b4_ic_media_sementes.csv`. |

**B3.1 in detail.**
- **Shared seeds.** Runs of different conditions with the same `simulationRun` share the simulator's random number generator state. They are bitwise identical (float32) before fault onset in 100% of the samples, in all 500 runs of every fault and in both partitions. For faults 8–13, 16–18 and 20 they also stay identical during the first post-onset samples.
- **Conflicting labels.** In the post-fault test convention, 1.0% of the samples carry conflicting physical labels; with the 52 instantaneous variables, no classifier can separate them. Excluding them changes macro F1 by +0.0020 to +0.0045, without changing the ranking.
- **Grouped bootstrap.** A bootstrap grouped by `simulationRun` (21 conditions together) changes the PU interval bounds by at most 0.0004.

Details: Supplementary Material S2 and `docs/revisao_pre_submissao/B3_1_ANALISE_REPETICOES.md`.

## Known limitations

- **Independence between conditions.** Run-level splitting does not make runs of different conditions independent when they share a `simulationRun` value.
  - The split manifest shuffled each class separately, so 498 of the 500 `simulationRun` values fall in training for some classes and in validation for others, and 5.8% of the validation samples are identical to training samples. Hyperparameter selection may therefore have been optimistic; the extent was not measured.
  - **Recommendation:** in future splits, assign all runs that share a `simulationRun` value to the same partition.
- **Statistical tests.** The Friedman and Wilcoxon–Holm tests and the class-stratified run-level bootstrap do not account for the dependence between conditions. The grouped bootstrap was run for the PU only, as a sensitivity analysis.
- **Float64 not checked.** Identity of vectors was established in float32 and not re-checked in float64.
- **Code version.** The executed version of the PU script was not preserved (see above).
- **Training-run variation.** Bootstrap intervals are conditional on the trained models: training runs were fixed across seeds, and the variation from other selections of training runs was not measured.
- **Early stopping.** The internal early-stopping validation of the PU gradient boosting was drawn by individual samples.
- **Ablations.** The gradient boosting ablation changes three factors at once (early stopping, number of iterations, share of data used for fitting) and does not separate them.
- **Simulated data.** All data come from a single generator.

## Protocols P1, P2 and P3

- **P3:** code and results are public at https://github.com/ricardoarfr/MEI0028-modelagem-e-simulacao.
- **P1 and P2:** their code is not publicly released. The configurations are given in Tables 3 and 4 of the manuscript, and the values used in the figures are listed, with their sources, in `figuras_manuscrito/valores_protocolos_individuais.csv`.

## Licence

The source code written by the authors (`*.py` files in this repository) is released under the MIT License (`LICENSE`). The MIT License does not cover, and does not relicense:
- the TEP data of Rieth et al. (2017), which are not redistributed here and remain under the terms set by their depositors on Harvard Dataverse (https://doi.org/10.7910/DVN/6C3JR1);
- the code and results of protocol P3, which belong to their repository;
- the text of the manuscript.

Results, tables and documentation are provided to support the article.

## How to cite

See `CITATION.cff`. Release v1.0.0, which corresponds to the submitted manuscript, is archived on Zenodo: https://doi.org/10.5281/zenodo.25389443
