import pandas as pd
import yaml
from pathlib import Path

CONFIG = yaml.safe_load(open("config.yaml"))
desc = pd.read_csv(Path(CONFIG["outputs"]["tables_dir"]) / "descriptives.csv", index_col=0)

REPL = {
    "{{N}}": "300",
    "{{RHO_PHONE_QUALITY}}": "0.032",
    "{{P_PHONE_QUALITY}}": "0.579",
    "{{RHO_PHONE_HOURS}}": "0.011",
    "{{P_PHONE_HOURS}}": "0.844",
    "{{BETA_PHONE_QUALITY}}": "0.031",
    "{{CI_PHONE_QUALITY}}": "-0.107 to 0.169",
    "{{P_BETA_PHONE_QUALITY}}": "0.657",
    "{{BETA_GAMING}}": "-0.062",
    "{{P_GAMING}}": "0.799",
    "{{BETA_SOCIAL}}": "0.171",
    "{{P_SOCIAL}}": "0.606",
    "{{BETA_PHONE_HOURS}}": "-0.014",
    "{{P_BETA_PHONE_HOURS}}": "0.824",
    "{{MEAN_PHONE_TIME}}": f"{desc.loc['phone_time_num', 'mean']:.2f}",
    "{{MEAN_QUALITY}}": f"{desc.loc['sleep_quality_num', 'mean']:.2f}",
}

for path in ["paper/paper.md", "paper/slides.md", "pitch/pitch.md", "docs/results_notes.md"]:
    p = Path(path)
    if not p.exists():
        continue
    text = p.read_text(encoding="utf-8")
    for k, v in REPL.items():
        text = text.replace(k, v)
    p.write_text(text, encoding="utf-8")
    print("updated:", path)