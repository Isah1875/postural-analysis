"""Subset of the BDS dataset: 30 young adults (written with LLM help)."""
import sys
from pathlib import Path
import pandas as pd

raw = Path(sys.argv[1])  # folder with the downloaded files
info = pd.read_csv(raw / "BDSinfo.txt", sep="\t")

# Keep the first 30 young adults who have all 12 trials
young = info[info.AgeGroup == "Young"]
young = young.groupby("Subject").filter(lambda s: len(s) == 12)
young = young[young.Subject.isin(young.Subject.unique()[:30])]

trials = []
for row in young.itertuples():
    df = pd.read_csv(raw / f"{row.Trial}.txt", sep="\t",
                     usecols=["Time[s]", "COPx[cm]", "COPy[cm]"])
    df.columns = ["time", "cop_x", "cop_y"]
    trials.append(df.assign(trial=row.Trial, subject=row.Subject,
                            vision=row.Vision, surface=row.Surface))

Path("data").mkdir(exist_ok=True)
pd.concat(trials).to_csv("data/balance_subset.csv.gz", index=False, float_format="%.4f")
print(young.Subject.nunique(), "subjects,", len(trials), "trials saved")