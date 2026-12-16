import pandas as pd
import yaml
from pathlib import Path

CONFIG = yaml.safe_load(open("config.yaml"))
RAW = CONFIG["data"]["raw_path"]
OUT = CONFIG["data"]["processed_path"]
N = CONFIG["sampling"]["n"]
SEED = CONFIG["sampling"]["random_state"]

df = pd.read_csv(RAW)
df.columns = ["age_group", "year", "sleep_hours", "bedtime", "phone_time",
              "sleep_quality", "study_late", "tired", "concentration", "late_reason"]

# Normalize dash characters to plain hyphen
def norm(s):
    return (s.str.replace("\u2013", "-", regex=False)
             .str.replace("\u2014", "-", regex=False)
             .str.replace("\u2212", "-", regex=False))

for col in ["sleep_hours", "bedtime", "phone_time", "sleep_quality",
            "study_late", "tired", "concentration"]:
    df[col] = norm(df[col])

df = df.sample(n=min(N, len(df)), random_state=SEED).reset_index(drop=True)

sleep_map = {"Less than 5 hours": 1, "5-6 hours": 2, "6-7 hours": 3,
             "7-8 hours": 4, "More than 8 hours": 5}
quality_map = {"Very Poor": 1, "Poor": 2, "Average": 3, "Good": 4, "Very Good": 5}
phone_map = {"Less than 15 minutes": 1, "15-30 minutes": 2, "30-60 minutes": 3,
             "1-2 hours": 4, "More than 2 hours": 5}
bed_map = {"Before 10 PM": 1, "10 PM-12 AM": 2, "12 AM-2 AM": 3,
           "2 AM-4 AM": 4, "After 4 AM": 5}
freq_map = {"Never": 1, "Rarely": 2, "Sometimes": 3, "Often": 4, "Always": 5}

df["sleep_hours_num"] = df["sleep_hours"].map(sleep_map)
df["sleep_quality_num"] = df["sleep_quality"].map(quality_map)
df["phone_time_num"] = df["phone_time"].map(phone_map)
df["bedtime_num"] = df["bedtime"].map(bed_map)
df["study_late_num"] = df["study_late"].map(freq_map)
df["tired_num"] = df["tired"].map(freq_map)
df["concentration_num"] = df["concentration"].map(freq_map)

df["gaming"] = (df["late_reason"] == "Gaming/Entertainment").astype(int)
df["social"] = (df["late_reason"] == "Phone/Social Media").astype(int)

Path(OUT).parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print(f"Saved {len(df)} rows to {OUT}")