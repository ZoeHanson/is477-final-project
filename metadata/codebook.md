# Data dictionary

The full integrated dataset contains one row per country or reporting economy per year. Together, `Country` and `Year` identify a row. An empty numeric cell means that the value is unavailable. A recorded zero is a measurement.

| Column | Type | Meaning |
|---|---|---|
| `Country` | Text | Standardized country or economy name used to match the three sources. |
| `Country Code` | Text | Three-character World Bank economy code. It is blank for rows without a World Bank observation. |
| `Year` | Integer | Calendar year for IMF unemployment and World Bank enrollment. The OECD export had no year column, so the team assigned 2023 as a provisional value for the join. |
| `TertiaryEnrollment` | Decimal, percent | World Bank gross tertiary enrollment ratio. The numerator includes enrolled students of all ages. The denominator is the population in the official tertiary education age group. The ratio can exceed 100%. |
| `UnemploymentRate` | Decimal, percent | IMF unemployment rate, measured as a percentage of the labor force. |
| `_merge` | Category | Indicates which sources supplied the country-year in the first join. `both` means World Bank and IMF, `left_only` means World Bank only, and `right_only` means IMF only. OECD coverage is tracked separately. |
| `qc_flag` | Category | Quality check for an attached OECD row. `ok` means all three shares are present and total within one percentage point of 100. `missing category` means at least one share is missing. `shares do not sum to 100` means the complete shares total more than one percentage point above or below 100. A blank means no OECD row was attached. |
| `attain_below_upper_sec` | Decimal, percent | Share of adults ages 25–64 whose highest completed education is below upper secondary. |
| `attain_upper_sec` | Decimal, percent | Share of adults ages 25–64 whose highest completed education is upper secondary or post-secondary non-tertiary. |
| `attain_tertiary` | Decimal, percent | Share of adults ages 25–64 whose highest completed education is tertiary. |

## Choosing a file

- `data/integrated/integrated_full.csv` contains all 1,279 country-year records from the World Bank–IMF join.
- `data/integrated/integrated_matched.csv` contains the 746 records with both enrollment and unemployment.
- `data/integrated/unmatched.csv` contains the 533 records missing one of those two measures. A row can still contain OECD attainment.
- Under the provisional 2023 assignment, 48 economies have attainment and unemployment data. Of these, 42 also have enrollment data.

## Known quality issues

Japan is missing its below-upper-secondary attainment share. Peru's three reported attainment shares total approximately 69.8%. We retained the source values and flagged both records. The original OECD reference year still needs to be verified before interpreting attainment and unemployment as same-year measurements.
