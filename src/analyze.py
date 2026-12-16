import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import yaml
from pathlib import Path

CONFIG = yaml.safe_load(open("config.yaml"))
df = pd.read_csv(CONFIG["data"]["processed_path"])
TABLES = Path(CONFIG["outputs"]["tables_dir"])
TABLES.mkdir(parents=True, exist_ok=True)

num_cols = ["sleep_hours_num", "sleep_quality_num", "phone_time_num",
            "bedtime_num", "study_late_num", "tired_num", "concentration_num"]

desc = df[num_cols].describe().T
desc.to_csv(TABLES / "descriptives.csv")

cor_rows = []
for c in ["sleep_hours_num", "sleep_quality_num", "tired_num", "concentration_num"]:
    rho, p = stats.spearmanr(df["phone_time_num"], df[c])
    cor_rows.append({"outcome": c, "rho": round(rho, 3), "p": round(p, 4)})
cor = pd.DataFrame(cor_rows)
cor.to_csv(TABLES / "correlations.csv", index=False)

m_quality = smf.ols(
    "sleep_quality_num ~ phone_time_num + gaming + social + C(age_group) + C(year) + study_late_num",
    data=df
).fit(cov_type="HC3")
(TABLES / "regression_quality.txt").write_text(m_quality.summary().as_text(), encoding="utf-8")

m_hours = smf.ols(
    "sleep_hours_num ~ phone_time_num + gaming + social + C(age_group) + C(year) + study_late_num",
    data=df
).fit(cov_type="HC3")
(TABLES / "regression_hours.txt").write_text(m_hours.summary().as_text(), encoding="utf-8")

conf_q = m_quality.conf_int().loc["phone_time_num"]
conf_h = m_hours.conf_int().loc["phone_time_num"]

print("=" * 64)
print("PASTE THESE VALUES INTO paper.md")
print("=" * 64)
print(f"N                    = {len(df)}")
print(f"RHO_PHONE_QUALITY    = {cor.loc[cor.outcome=='sleep_quality_num','rho'].values[0]:.3f}")
print(f"P_PHONE_QUALITY      = {cor.loc[cor.outcome=='sleep_quality_num','p'].values[0]:.4f}")
print(f"RHO_PHONE_HOURS      = {cor.loc[cor.outcome=='sleep_hours_num','rho'].values[0]:.3f}")
print(f"P_PHONE_HOURS        = {cor.loc[cor.outcome=='sleep_hours_num','p'].values[0]:.4f}")
print(f"BETA_PHONE_QUALITY   = {m_quality.params['phone_time_num']:.3f}")
print(f"CI_PHONE_QUALITY     = [{conf_q[0]:.3f}, {conf_q[1]:.3f}]")
print(f"P_BETA_PHONE_QUALITY = {m_quality.pvalues['phone_time_num']:.4f}")
print(f"BETA_GAMING          = {m_quality.params['gaming']:.3f}")
print(f"P_GAMING             = {m_quality.pvalues['gaming']:.4f}")
print(f"BETA_SOCIAL          = {m_quality.params['social']:.3f}")
print(f"P_SOCIAL             = {m_quality.pvalues['social']:.4f}")
print(f"BETA_PHONE_HOURS     = {m_hours.params['phone_time_num']:.3f}")
print(f"P_BETA_PHONE_HOURS   = {m_hours.pvalues['phone_time_num']:.4f}")
print("=" * 64)