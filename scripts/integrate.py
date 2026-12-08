from pathlib import Path
import pandas as pd

cleaned = Path("build/data/cleaned")
output = Path("build/data/integrated")
output.mkdir(parents=True, exist_ok=True)

wb = pd.read_csv(cleaned / "worldbank_clean.csv")
imf = pd.read_csv(cleaned / "imf_clean.csv")
oecd = pd.read_csv(cleaned / "oecd_clean.csv")

wb = wb.rename(columns={"Country Name": "Country"})
keys = ["Country", "Year"]

full = wb.merge(imf, on=keys, how="outer", indicator=True, validate="one_to_one")
full = full.merge(oecd, on=keys, how="left", validate="one_to_one")

matched = full[full["_merge"] == "both"]
unmatched = full[full["_merge"] != "both"]

full.to_csv(output / "integrated_full.csv", index=False)
matched.to_csv(output / "integrated_matched.csv", index=False)
unmatched.to_csv(output / "unmatched.csv", index=False)

print(f"Full: {len(full)}, matched: {len(matched)}, unmatched: {len(unmatched)}")
