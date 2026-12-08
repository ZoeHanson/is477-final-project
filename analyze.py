from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

results = Path("results")
results.mkdir(exist_ok=True)

data = pd.read_csv("data/integrated/integrated_full.csv")

enrollment = "TertiaryEnrollment"
unemployment = "UnemploymentRate"
attainment = "attain_tertiary"

summary = data[[enrollment, unemployment, attainment]].describe().round(2)
summary.to_csv(results / "summary_statistics.csv")

matched = data.dropna(subset=[enrollment, unemployment])
overall_r = matched[enrollment].corr(matched[unemployment])

attainment_data = data.dropna(subset=[attainment, unemployment])
attainment_r = attainment_data[attainment].corr(attainment_data[unemployment])

correlations = pd.DataFrame({
    "comparison": [
        "Enrollment and unemployment, 2017-2025",
        "Attainment and unemployment, provisional 2023"
    ],
    "observations": [len(matched), len(attainment_data)],
    "correlation": [overall_r, attainment_r]
})

correlations.round(3).to_csv(results / "correlations.csv", index=False)

yearly_results = []

for year, group in matched.groupby("Year"):
    yearly_results.append({
        "year": year,
        "countries": len(group),
        "correlation": group[enrollment].corr(group[unemployment])
    })

yearly = pd.DataFrame(yearly_results)
yearly.round(3).to_csv(results / "correlations_by_year.csv", index=False)

enrollment_data = data.dropna(subset=[enrollment])
us_data = enrollment_data[enrollment_data["Country"] == "United States"]
us_results = []

for year in sorted(us_data["Year"].unique()):
    same_year = enrollment_data[enrollment_data["Year"] == year]
    us_rate = same_year.loc[same_year["Country"] == "United States", enrollment].iloc[0]
    other_rates = same_year.loc[same_year["Country"] != "United States", enrollment]

    us_results.append({
        "year": year,
        "us_enrollment": us_rate,
        "other_countries_median": other_rates.median(),
        "other_countries_count": len(other_rates),
        "difference_percentage_points": us_rate - other_rates.median()
    })

us_comparison = pd.DataFrame(us_results)
us_comparison.round(2).to_csv(results / "us_comparison.csv", index=False)

data_2023 = matched[matched["Year"] == 2023]
outlier_tables = []

for measure in [enrollment, unemployment]:
    q1 = data_2023[measure].quantile(0.25)
    q3 = data_2023[measure].quantile(0.75)
    iqr = q3 - q1
    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outside_limits = (data_2023[measure] < lower_limit) | (data_2023[measure] > upper_limit)
    unusual = data_2023.loc[outside_limits, ["Country", "Year", measure]].copy()
    unusual = unusual.rename(columns={measure: "value"})
    unusual["measure"] = measure
    outlier_tables.append(unusual)

outliers = pd.concat(outlier_tables, ignore_index=True)
outliers.round(2).to_csv(results / "outliers_2023.csv", index=False)

plt.figure(figsize=(8, 5))
plt.scatter(data_2023[enrollment], data_2023[unemployment], alpha=0.7)
plt.title("Tertiary enrollment and unemployment in 2023")
plt.xlabel("Gross tertiary enrollment (%)")
plt.ylabel("Unemployment rate (%)")
plt.tight_layout()
plt.savefig(results / "enrollment_vs_unemployment.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.plot(yearly["year"], yearly["correlation"], marker="o")
plt.axhline(0, color="gray", linewidth=1)
plt.xticks(yearly["year"])
plt.ylim(-1, 1)
plt.title("Enrollment and unemployment correlation by year")
plt.xlabel("Year")
plt.ylabel("Pearson correlation")
plt.tight_layout()
plt.savefig(results / "correlation_by_year.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.plot(us_comparison["year"], us_comparison["us_enrollment"], marker="o", label="United States")
plt.plot(us_comparison["year"], us_comparison["other_countries_median"],
         marker="o", label="Median of other reporting countries")
plt.title("U.S. tertiary enrollment compared with other countries")
plt.xlabel("Year")
plt.ylabel("Gross tertiary enrollment (%)")
plt.legend()
plt.tight_layout()
plt.savefig(results / "us_enrollment_comparison.png", dpi=150)
plt.close()

print(correlations.round(3).to_string(index=False))
print()
print(yearly.round(3).to_string(index=False))
print()
print("Saved the analysis tables and graphs in the results folder.")