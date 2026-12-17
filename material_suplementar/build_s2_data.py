# Gera as tabelas CSV do Material Suplementar S2.
# Uso: python build_s2_data.py resultados/auditoria_pre_submissao material_suplementar/S2_data
import json, pandas as pd, sys
X=sys.argv[1]; O=sys.argv[2]
d=json.load(open(f"{X}/b3_1_bootstrap_agrupado.json"))
b4=pd.read_csv(f"{X}/b4_ic_media_sementes.csv").set_index("modelo")
b4d=pd.read_csv(f"{X}/b4_diferencas_media_sementes.csv")
nm={"RL":"Logistic regression","SVM":"SVM","AD":"Decision tree","RF":"Random Forest","GB":"Gradient boosting","XGB":"XGBoost"}
rows=[]
for m in d["modelos"]:
    k=m["modelo"]
    rows.append(dict(model=nm[k], macro_f1_mean=m["f1_media"],
      macro_f1_ci_class_stratified_low=b4.loc[k,"f1_ic95_inf"], macro_f1_ci_class_stratified_high=b4.loc[k,"f1_ic95_sup"],
      macro_f1_ci_grouped_low=m["f1_ic_agrupado"][0], macro_f1_ci_grouped_high=m["f1_ic_agrupado"][1],
      mcc_mean=m["mcc_media"], mcc_ci_class_stratified_low=b4.loc[k,"mcc_ic95_inf"], mcc_ci_class_stratified_high=b4.loc[k,"mcc_ic95_sup"],
      mcc_ci_grouped_low=m["mcc_ic_agrupado"][0], mcc_ci_grouped_high=m["mcc_ic_agrupado"][1]))
pd.DataFrame(rows).to_csv(f"{O}/S2_table3_models_CI.csv",index=False)
rows=[]
for x in d["diferencas"]:
    r=b4d[(b4d.a==x["a"])&(b4d.b==x["b"])].iloc[0]
    rows.append(dict(comparison=f'{nm[x["a"]]} - {nm[x["b"]]}', macro_f1_diff=x["dif_f1"],
      macro_f1_ci_class_stratified_low=r.f1_ic95_inf, macro_f1_ci_class_stratified_high=r.f1_ic95_sup,
      macro_f1_ci_grouped_low=x["f1_ic_agrupado"][0], macro_f1_ci_grouped_high=x["f1_ic_agrupado"][1],
      mcc_diff=x["dif_mcc"], mcc_ci_class_stratified_low=r.mcc_ic95_inf, mcc_ci_class_stratified_high=r.mcc_ic95_sup,
      mcc_ci_grouped_low=x["mcc_ic_agrupado"][0], mcc_ci_grouped_high=x["mcc_ic_agrupado"][1]))
pd.DataFrame(rows).to_csv(f"{O}/S2_table4_pairwise_differences_CI.csv",index=False)
b1=pd.read_csv(f"{X}/b1_diferenca_RF_XGB.csv").set_index("sementes")
v=d["voto_RF_menos_XGB"]; rows=[]
for sd in ["42","123","2024"]:
    rows.append(dict(seed=sd, rf_minus_xgb=v["por_semente"][sd]["dif"], ci_class_stratified_low=b1.loc["s"+sd,"ic95_inf"], ci_class_stratified_high=b1.loc["s"+sd,"ic95_sup"], ci_grouped_low=v["por_semente"][sd]["ic_agrupado"][0], ci_grouped_high=v["por_semente"][sd]["ic_agrupado"][1]))
rows.append(dict(seed="mean of three", rf_minus_xgb=v["media_sementes"]["dif"], ci_class_stratified_low=b1.loc["media_sementes","ic95_inf"], ci_class_stratified_high=b1.loc["media_sementes","ic95_sup"], ci_grouped_low=v["media_sementes"]["ic_agrupado"][0], ci_grouped_high=v["media_sementes"]["ic_agrupado"][1]))
pd.DataFrame(rows).to_csv(f"{O}/S2_table5_runlevel_vote_RF_minus_XGB.csv",index=False)
s=pd.read_csv(f"{X}/b3_1_sensibilidade_metricas.csv")
s["model"]=s.modelo.map(nm); s["subset"]=s.subconjunto.map({"todas":"all post-fault samples","sem_repetidas_entre_condicoes":"without samples repeated across conditions","sem_rotulo_conflitante":"without conflicting-label samples"})
s[["model","semente","subset","linhas","f1_macro","mcc"]].rename(columns={"semente":"seed","linhas":"samples","f1_macro":"macro_f1"}).to_csv(f"{O}/S2_table2_sensitivity_conflicting_samples.csv",index=False)
for p,lab in [("train","training"),("test","test")]:
    t=pd.read_csv(f"{X}/b3_1_sementes_{p}.csv").rename(columns={"falha":"fault","igual_normal_pre":"share_identical_to_normal_pre_fault","igual_normal_pos":"share_identical_to_normal_post_fault","execucoes_pre_inteiramente_iguais_normal":"runs_fully_identical_pre_fault","execucoes_iguais_normal_ate_o_fim":"runs_identical_to_the_end","mediana_amostras_pos_falha_ate_divergir":"median_post_onset_samples_until_divergence","igual_falha1_pre":"share_identical_to_fault1_pre_fault","igual_falha1_pos":"share_identical_to_fault1_post_fault"})
    t.to_csv(f"{O}/S2_table1_shared_seeds_{lab}.csv",index=False)
print("ok")
