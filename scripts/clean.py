from pathlib import Path
import json
import re
import pandas as pd

output = Path("build/data/cleaned")
output.mkdir(parents=True, exist_ok=True)

files = {
    "imf": "IMF raw data.csv",
    "worldbank": "World Bank Group Raw data.csv",
    "oecd": "OECD Raw data.csv"
}

for source, filename in files.items():
    data = pd.read_csv(Path("build/raw") / filename)
    history_file = Path("openrefine") / f"{source}_history.json"
    operations = json.loads(history_file.read_text())

    country = "Country Name" if source == "worldbank" else "Country"
    data[country] = data[country].str.strip()

    for operation in operations:
        if operation["op"] == "core/row-removal":
            rule = operation["engineConfig"]["facets"][0]
            break

    if source == "worldbank":
        excluded = re.findall(r'"([^"]+)"', rule["expression"])
    else:
        excluded = [item["v"]["v"] for item in rule["selection"]]

    data = data.loc[~data[rule["columnName"]].isin(excluded)].copy()

    if source == "imf":
        endings = r",\s*(Republic of|Principality of|Kingdom of the Netherlands|Kingdom of|Democratic Republic of)$"
        data[country] = data[country].str.replace(endings, "", regex=True)

    for operation in operations:
        if operation["op"] == "core/mass-edit":
            for edit in operation["edits"]:
                data[country] = data[country].replace(edit["from"], edit["to"])

    if source == "oecd":
        for operation in operations:
            if operation["op"] == "core/column-rename":
                data = data.rename(columns={
                    operation["oldColumnName"]: operation["newColumnName"]
                })

        shares = data[["attain_below_upper_sec", "attain_upper_sec", "attain_tertiary"]]
        data.insert(1, "Year", 2023)
        data.insert(1, "qc_flag", "ok")
        data.loc[(shares.sum(axis=1) - 100).abs() > 1, "qc_flag"] = "shares do not sum to 100"
        data.loc[shares.isna().any(axis=1), "qc_flag"] = "missing category"

    else:
        years = [str(year) for year in range(2017, 2026)]

        if source == "worldbank":
            identifiers = [country, "Country Code"]
            measure = "TertiaryEnrollment"
        else:
            identifiers = [country]
            measure = "UnemploymentRate"

        data = data.melt(
            id_vars=identifiers,
            value_vars=years,
            var_name="Year",
            value_name=measure
        )
        data = data.dropna(subset=[measure])
        data["Year"] = data["Year"].astype(int)

    data.to_csv(output / f"{source}_clean.csv", index=False)
    print(f"Cleaned {source}: {len(data)} rows")
