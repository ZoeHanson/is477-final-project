from pathlib import Path
import pandas as pd

files = [
    "cleaned/imf_clean.csv",
    "cleaned/oecd_clean.csv",
    "cleaned/worldbank_clean.csv",
    "integrated/integrated_full.csv",
    "integrated/integrated_matched.csv",
    "integrated/unmatched.csv"
]

checks = []

for filename in files:
    original = pd.read_csv(Path("data") / filename)
    rebuilt = pd.read_csv(Path("build/data") / filename)

    country = "Country Name" if "Country Name" in rebuilt.columns else "Country"
    keys = [country, "Year"]

    if rebuilt[keys].isna().any().any():
        raise ValueError(f"Missing country or year in {filename}")

    if rebuilt.duplicated(keys).any():
        raise ValueError(f"Duplicate country-year pair in {filename}")

    original = original.set_index(keys).sort_index()
    rebuilt = rebuilt.set_index(keys).sort_index()

    pd.testing.assert_frame_equal(
        original,
        rebuilt,
        check_like=True,
        rtol=1e-10,
        atol=1e-10
    )

    checks.append({
        "file": filename,
        "rows": len(rebuilt),
        "matches_milestone": True
    })

pd.DataFrame(checks).to_csv("build/results/integration_qa.csv", index=False)
print("All six tables match the reviewed project files.")
