import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import yaml
from pathlib import Path

CONFIG = yaml.safe_load(open("config.yaml"))
df = pd.read_csv(CONFIG["data"]["processed_path"])
FIG = Path(CONFIG["outputs"]["figures_dir"])
FIG.mkdir(parents=True, exist_ok=True)

order_phone = ["Less than 15 minutes", "15-30 minutes", "30-60 minutes",
               "1-2 hours", "More than 2 hours"]

plt.figure(figsize=(7, 4))
sns.boxplot(x="phone_time", y="sleep_quality_num", data=df, order=order_phone)
plt.xticks(rotation=25, ha="right")
plt.xlabel("Phone time before sleep")
plt.ylabel("Sleep quality (1-5)")
plt.tight_layout()
plt.savefig(FIG / "phone_vs_quality.png", dpi=300)
plt.close()

plt.figure(figsize=(7, 4))
sns.boxplot(x="late_reason", y="sleep_quality_num", data=df)
plt.xticks(rotation=25, ha="right")
plt.xlabel("Main reason for sleeping late")
plt.ylabel("Sleep quality (1-5)")
plt.tight_layout()
plt.savefig(FIG / "reason_vs_quality.png", dpi=300)
plt.close()

print("Figures saved to", FIG)