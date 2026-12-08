from pathlib import Path
import pandas as pd

results = Path("build/results")
results.mkdir(parents=True, exist_ok=True)
summary = []

for file in sorted(Path("build/raw").glob("*.csv")):
    data = pd.read_csv(file)
    country = "Country Name" if "Country Name" in data.columns else "Country"
    years = [column for column in data.columns if column.isdigit()]

    if years:
        measurements = data[years]
    else:
        measurements = data.drop(columns=[country])

    summary.append({
        "file": file.name,
        "rows": len(data),
        "missing_country_labels": data[country].isna().sum(),
        "duplicate_country_labels": data[country].duplicated().sum(),
        "missing_measurements": measurements.isna().sum().sum(),
        "first_year": min(years) if years else None,
        "last_year": max(years) if years else None
    })

pd.DataFrame(summary).to_csv(results / "raw_profile.csv", index=False)
