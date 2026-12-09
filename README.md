# Higher Education and Employment: A Global Analysis of Educational Attainment and Unemployment Rate

## Contributors

- Anthony Wang

- Zoe Hanson

- Sambhavi Bihari

- Sarah Hafeez

## Summary

This project seeks to investigate the relationship between higher education and unemployment rates across countries around the world. Our motivation is to understand whether pursuing a college degree is associated with higher employment and whether higher education represents a worthwhile investment for individuals. Our research focuses on four main questions: Is there a correlation between higher education rates and lower unemployment rates? Has this relationship changed over the past decade? How does college enrollment in the United States compare with other countries? Can we identify countries that stand out as outliers in terms of educational attainment and unemployment? Through data cleaning, integration, statistical analysis, and visualizations, we aim to identify global trends and better understand the relationship between higher education and employment outcomes.

Our project includes datasets from three separate international organizations: [the International Monetary Fund (IMF)](https://github.com/shafeez199/is477-final-project/blob/main/IMF%20raw%20data.csv), [the Organisation for Economic Co-operation and Development (OECD)](https://github.com/shafeez199/is477-final-project/blob/main/OECD%20Raw%20data.csv), and [the World Bank](https://github.com/shafeez199/is477-final-project/blob/main/World%20Bank%20Group%20Raw%20data.csv). The first dataset from the IMF provides the unemployment rate of countries from 2017 to 2026, the OECD dataset provides the education level of each country’s adult population, and the World Bank dataset provides gross tertiary enrollment ratios from 1960 to 2025. All three datasets are publicly accessible online.

To answer these questions, we cleaned the three datasets in OpenRefine, standardized country names, removed aggregate groups such as regions and income levels, and reshaped each file into a country-year format before integrating them in pandas. [The integrated dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_full.csv) has 1,279 country-year records, of which 746 have both enrollment and unemployment measurements and were included in the correlation analysis. Across the available observations for each measure, tertiary enrollment was 51.46%, unemployment was about 7.56%, and tertiary attainment was 37.68%. See [summary_statistics.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/summary_statistics.csv).

Our analysis found a weak negative relationship between higher education and unemployment. Across 746 records from 2017 to 2025, tertiary enrollment and unemployment had a Pearson correlation of -0.094. Tertiary attainment showed a stronger negative correlation of -0.397 across 48 countries, using 2023 as an unverified placeholder for the OECD data, so we treat it as preliminary. Moreover, the United States had a higher gross tertiary enrollment rate than the median of other countries from 2017 to 2022, but U.S. enrollment fell from 88.17% to 79.36% while the median for other countries rose from 49.15% to 55.06%. We also identified a couple outliers in our analysis. This includes an unusually high unemployment rate for three countries in 2023: South Africa (32.38%), Jordan (21.98%), and Ukraine (19.07%). In short, our results show a modest association between higher education and lower unemployment, but not causation. A limitation discussed further in this report is that the data are aggregated at the country level and do not account for economic factors such as GDP or individual salaries, tuition costs, and job prospects. Additionally, future research could incorporate more economic variables, using attainment data covering multiple years, and comparing countries that report in every year.

The annual correlations were near zero or weakly negative through 2024, followed by a positive correlation in 2025 based on only eight matched countries. We therefore interpret this last result cautiously. The following sections describe the datasets, their quality, the cleaning and integration decisions, and the findings in greater detail.

## Data profile

### Dataset 1: IMF World Economic Outlook

The structure of the dataset is in a “wide” format, meaning each row is one country and each year from 2017 to 2026 has its own column. There are a total of 14 columns and 120 rows. The other columns included the country name, indicator (unemployment rate), frequency (annual), and scale. There is a total of 120 rows of data, divided into 116 countries and four groups; the four groups are Advanced Economies, the G7, the Euro area, and Other Advanced Economies.

Next, the content. This dataset is rather straightforward, containing the unemployment rates for each country based on the World Economic Outlook database from 2017 to 2026. Note that there are some countries that do not have complete unemployment rates for all years, such as Tunisia, Venezuela, Republic of Kosovo, Jamaica, and more. The metadata also includes a description of the dataset, stating that projections are given for 2026, indicating that the unemployment rate for 2026 is subject to change.

Third, the characteristics of the dataset. Except for the yearly columns that contain numerical entries, the other columns previously mentioned contain text entries. The yearly columns store numbers to the third decimal. The projection of 2026 unemployment rate is also a special characteristic of this dataset. There is no country code column, so the file must be matched to other dataset by name. Moreover, the IMF uses formal names such as “Korea, Republic of”, which would be an issue if the other two datasets use different identifiers.

The legal issues from this dataset includes commercial reuse, as the IMF has a policy that anyone who reuses and modifies the data must cite the source, while the IMF’s name, seal and logo are protected. Ethically, the main concern is the use of projection in 2026 unemployment rate. Since these values are forecast, they must be mentioned that they are not factual.

In connection with our research question and goal, this dataset supplies the outcome we wish to understand. It provides the unemployment rate for every country each year since 2017, which helps in analyzing the change in unemployment over time and tracing the United States’ rate relative to others and identifying outliers where the unemployment rate is unusually high or low. In short, this dataset obtained from the IMF World Economic Outlook serves as the dependent variable that our report attempts to explain.

Repository dataset: [IMF raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/IMF%20raw%20data.csv).

### Dataset 2: OECD Educational Attainment

The second database is from the OECD data explorer and is part of the OECD’s Education at a Glance data. The structure of the dataset contains a table with 51 rows and four columns, comprising the country and the education levels: below upper secondary education, upper secondary or post-secondary non-tertiary education, and tertiary education. Of the 51 rows, 48 are countries and three are aggregates of the OECD average, the G20, and the European Union with 25 countries.

In a deeper dive into the content of the OECD dataset, it provides the highest level of education of adults aged 25 to 64. The three levels are below upper secondary education, upper secondary or post-secondary non-tertiary education, and tertiary education. The first level, below upper secondary education, includes the percentage of adults that did not complete high school. This covers those who finished only elementary school and did not graduate with a high school diploma. The second level, upper secondary or post-secondary non-tertiary education, addresses adults who finished secondary school or a short program that does not fulfill the level of a college degree. Some examples are vocational or technical tracks, or GED. The final level, tertiary education, includes adults who completed any kind of higher education, such as community college programs, bachelor’s degrees, or higher. The three columns are percentages that add up to 100%.

Next, this dataset contains an important characteristic: each country has only one observation, and the source extract does not identify its reference year. We assigned 2023 provisionally for integration. There are also missing values: all of the G20’s and Japan’s value under “below upper secondary education” are missing, so this is a problem that we would need to resolve. Furthermore, Peru’s three percentages add up to only 69.8%, which would require further analysis and checks.

In terms of legal and ethical issues, the OECD data terms require attribution and carrying the acknowledgment requirement forward; dataset-specific restrictions or third-party rights may apply. Our analysis identified that there are two ethical concerns related to this dataset. First, the file has a short list of countries, which might limit how much we can generalize to the population. The second is ecological fallacy, where drawing conclusions from grouped data might lead to a misinterpretation of trends or results. These are issues that we will put into consideration while interpreting results.

This dataset measures the level of education that an adult has completed, so it is our most direct measure of how educated a country's workforce is. This dataset allows us to compare the percentage of tertiary education with unemployment rates across countries. We hope to identify trends such as high attainment leads to lower unemployment, or any changes in our expectations. Since this is only a snapshot, it supports comparing countries such as the United States to others, but not assessing change over a period of time.

Repository dataset: [OECD Raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/OECD%20Raw%20data.csv).

### Dataset 3: World Bank Tertiary Enrollment

The last database comes from the World Bank's World Development Indicators. The table has 266 rows and one column for each year from 1960 to 2025, along with country name, country code, indicator name, and indicator code. This dataset is the largest in terms of structure in the three datasets, with the gross percentage of tertiary enrollment spanning 65 years.

The contents of the dataset mainly includes the gross enrollment ratio, which is the number of students enrolled in bachelor’s, master’s or doctoral degree programs, divided by the population of the age group that corresponds to the tertiary education. In simple terms, this numerical percentage shows the number of people enrolled in higher education relative to the number of people who are in the official tertiary education age group. Since this counts students outside that official age group, the percentage can exceed 100. This specific dataset contains 68 values that exceed 100%, with a maximum of 166%. This indicates that enrolled students also include those that are not in the age range, such as older or part-time students who take programs while working or after working for a while.

The characteristics of this dataset has been previously mentioned, where the numerical entries for each yearly column is a percentage of the number of enrolled students in college-level programs based on the population of college-age students. There is a negative characteristic for this dataset; despite having the longest history of values, only about 42 percent of country-year cells contain a value. Since data acquisition and recording has evolved throughout the years, the number of reporting countries has grown over time, with only 55 in 1970 and up to 192 in 2015. Certain rows such as Bolivia, Kosovo, South Sudan, and the Solomon Islands have no data entries. These are considerations that our report will attempt to resolve.

When evaluating legal issues, the World Bank dataset is also released under CC BY 4.0, so it is legally safe for us to reuse and share the data as long as we credit the source. Furthermore, the World Bank states that we must not suggest that they endorse our work, or use their name or logo to suggest that they approve of our work. In addition, the dataset has minimal ethical constraints because the data is aggregated at the country level and does not identify any data related to an individual student, reducing individual privacy and consent concerns. One caveat is the fair presentation of this dataset. Since multiple entries are empty, our results will be limited to the countries that have data and we will avoid drawing conclusions about countries that are incomplete.

Relevant to our research questions, this dataset helps measure how much higher education a country has provided over time. The entries in the dataset serve as an independent variable that can analyze the relationship between enrollment in higher education and unemployment rates. Additionally, we can identify outliers, such as countries with high enrollment in college-level education but high unemployment rates.

Repository dataset: [World Bank Group Raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/World%20Bank%20Group%20Raw%20data.csv).

## Data quality

### Accuracy

All three datasets have strong syntactic accuracy, but some doubts are raised when evaluating semantic accuracy. The IMF file is clean syntactically, where every column value containing rates is numeric with only three decimals, no repetition of countries, and all unemployment rates fall between 0 and 100. On the other hand, when assessing semantic accuracy, some values are questionable. For example, Sudan’s rate rises from 22 percent in 2019 up to 60 percent in 2024, which is a sharp contrast to other changes in the dataset. Next, the OECD dataset also has strong syntactic accuracy, with all values being numeric, non-negative, and carrying up to 14 decimals. Semantically, the one issue with the dataset is that Peru’s aggregate education percentages does not add up to 100 percent. This is possibly a source or reporting problem that diminishes the semantic accuracy of the data entry. Finally, the World Bank data also maintains syntactic accuracy with no negative or non-numeric entries. In terms of semantic accuracy, although 68 values of enrollment in high education exceed 100 percent, this is valid because the gross enrollment ratio counts students of all ages against the population of students in that specific age range, as mentioned previously. There are some sharp changes in between years, such as Russia’s ratio changing about 40 percent in 2023 that would need further assessment.

### Completeness

The IMF file is lacking in the aspect of column and population completeness. Although most fields are filled, 15 rows have at least one missing year value, and the gaps are concentrated in more recent years. The file also lists 116 countries and 4 aggregate groups that do not compare directly with other datasets due to differences in countries listed. Otherwise, the dataset maintains temporal completeness because the 2017 to 2026 range provides a long 10 year window for analysis. Second, the OECD dataset also has problems with column and population completeness, as well as temporal completeness. The dataset has four rows, including the G20’s and Japan’s “below upper secondary education”, that are missing. In terms of population completeness, the file only covers 48 countries, which is the smallest list of the three datasets. The dataset has the biggest gap in temporal completeness, since each country only has one observation with an unconfirmed reference year so there is no time range that can analyze differences over time. Last, the World Bank dataset lacks in column completeness the most. About 58 percent of the cells are empty, with 18 rows having no data at all for countries such as Bolivia, Kosovo, and South Sudan. A total of 149 rows have gaps within their series from 1960 to 2025. Thus, despite having the largest time range of data, there are many null fields that would need to be cleaned. Overall, these three datasets have incomplete and null fields that create a low quality of the completeness dimension.

### Timeliness

Both the IMF and World Bank files contain multiple years of data, allowing us to examine changes in unemployment and tertiary enrollment over time. However, the OECD file contains only a snapshot of educational attainment rates, and the reference year is not recorded in the source extract. The IMF includes 2026 projections, which are not observed unemployment values, and the World Bank has limited coverage in its most recent years. Although the original assessment identified recent source updates, the precise download dates and IMF release are not recorded in our source CSVs. We therefore retained the exact source extracts and pinned the acquisition script to a specific repository commit. This improves reproducibility but does not resolve the limitations of the most recent observations.

### Consistency

Each file has its own schema and restraints that must be followed. In the IMF file, the indicator, frequency, and scale are identical in each row. Each country only appears once, and every value is within the range of 0 to 100 percent. The format style of the country names is also a distinct rule, such as the Republic of Korea being labeled as “Korea, Republic of”, which differs from the other two datasets. Second, the OECD file has a schema of three education levels per country and also has no duplicates. The only issue with consistency is the previously mentioned incompleteness of Peru’s data entries that do not sum up to 100%. Otherwise, the dataset maintains consistent rules of data entries. Third, the World Bank data has key rules as well. Each row consists of one indicator code, the country code, indicator name, and percentage entries for each column from 1960 to 2025. However, it does not maintain a high quality of consistency because a large number of rows have empty fields and incomplete data. In conclusion, the biggest issue remains the null fields, but each dataset still maintains consistency based on its schema.

### Post-integration assessment

The [full integrated dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_full.csv) contains 1,279 unique country-year records, with no duplicate keys. Of these, 746 are [matched records](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_matched.csv) and 533 are [unmatched records](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/unmatched.csv). Of the 91 matched observations in 2023, 42 also have an OECD tertiary attainment value under the provisional year assignment. The other six OECD countries match IMF unemployment data but lack enrollment data for that year. Our [raw data profiling script](https://github.com/shafeez199/is477-final-project/blob/main/scripts/profile.py) and [quality assessment script](https://github.com/shafeez199/is477-final-project/blob/main/scripts/assess.py) document the checks; the saved [raw_profile.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/raw_profile.csv) and [integration_qa.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/integration_qa.csv) provide the results. All six rebuilt tables matched the reviewed milestone files.

## Data cleaning

During the initial data quality assessment, our datasets had multiple inconsistencies. For example, there were missing values, inconsistent country names, different years, and dataset hierarchy. For our data cleaning process, we used OpenRefine to clean and standardize the datasets, and then integrated them with Pandas.

### Dataset 1: IMF World Economic Outlook

For the IMF World Economic Outlook dataset, we removed any values that represent one economic group. This is because our research questions focus on individual countries' higher education and employment rates, and not their economic status. So, we removed Advanced Economies, the G7, the Euro Area, and Other Advanced Economies from the IMF dataset.

During the initial data quality assessment, country names had different country name identifiers. To standardize the country names, we used the World Bank’s data country names and codes. The country names that were standardized were “Czech Republic” (changed to Czechia), “Vietnam” (changed to Viet Nam), and “China, People’s Republic of” (changed to China). We also removed any remaining trailing whitespace by using regex transformations and mass-editing functions. This dataset structure also needed to be changed. The yearly columns were individual values, so we transposed these columns from 2017-2025, and split the values into two new columns, Year and UnemploymentRate. These values were then converted into numerical values, so we can use them for future statistical analysis.

Cleaned dataset: [data/cleaned/imf_clean.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/imf_clean.csv).

### Dataset 2: OECD Educational Attainment

For the OECD Educational Attainment dataset, we also removed similar values that represent economic groups, and standardized the country names using the World Bank dataset. We also renamed three educational attainment columns to attain_below_upper_sec, attain_upper_sec, and attain_tertiary, and converted them to numerical values.

With the OECD dataset, there were some data quality issues due to the dataset not having a year column. From our previous datasets, we used a country and year as identifiers for our dataset, so we assigned 2023 to each OECD value observation. 2023 was used as a placeholder, and we used it just for our data integration method. To address missing values in this dataset, we observed that Japan had a missing value for the below upper secondary education category and Peru's educational attainment percentages total 69.8% instead of 100%. In OpenRefine, we created a new column, qc_flag, which flags any missing categories and observations where educational attainment percentages are less than or more than 100%. Based on our qc_flag column, there were two remaining values that did not pass these requirements. So instead of removing them, we retained them just to maintain transparency in our data and allowed us to reference any data quality issues without altering the original dataset.

Cleaned dataset: [data/cleaned/oecd_clean.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/oecd_clean.csv).

### Dataset 3: World Bank Tertiary Enrollment

The World Bank tertiary enrollment dataset originally held data from 1960 to 2025. But since our IMF dataset started in 2017, we focused this dataset's years from 2017 to 2025. As with the other datasets, we removed any aggregated entries using the World Bank’s country codes. For example, we removed values in the geographic regions, income groups, etc., and we also removed any excessive and trailed white spaces from the country names. In the World Bank dataset, we transposed the yearly columns into two separate columns: Year and Tertiary Enrollment. We also ensured that blank enrollment measurements were not included and that these new columns were converted to numerical values.

Cleaned dataset: [data/cleaned/worldbank_clean.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/worldbank_clean.csv).

### Data integration

After we cleaned all three datasets, the World Bank dataset contains 1,018 values, the IMF dataset contains 1,007 values, and the OECD dataset contains 48 values. Following data cleaning, we also checked for any duplicate country-year values, and there were no duplicate records. Using Jupyter Notebook, we then imported our clean datasets. We used pandas to join these data sets together, and an outer join was used between the World Bank and the IMF datasets. We used a full outer join by having country and year as a shared join keys. Then, for our OECD dataset, a left join was used to incorporate this data. After incorporating these three datasets, there were 1,279 records. Out of these records, only 746 had tertiary enrollment and unemployment measurements, 272 records contained enrollment measurements, and only 261 records contained unemployment measurements.

This data cleaning process overall improved the usability, consistency of our datasets. This allowed our data to be formatted in a consistent structure, and holistically work together. This is because we standardized the country names, the years' data types, and also the structure of each dataset. Although we had some limitations with the data, like assigning 2023 to the OECD data, overall, cleaning this data allowed us to analyze and visualize this data, highlighting the relationship between higher education and unemployment.

Our OpenRefine operation histories ([IMF](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/imf_history.json), [OECD](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/oecd_history.json), [WORLDBANK](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/worldbank_history.json)) preserve the original cleaning transformations. The [integration notebook](https://github.com/shafeez199/is477-final-project/blob/main/integrate.ipynb) documents the original joins. The automated workflow uses [scripts/clean.py](https://github.com/shafeez199/is477-final-project/blob/main/scripts/clean.py) and [scripts/integrate.py](https://github.com/shafeez199/is477-final-project/blob/main/scripts/integrate.py).

Integrated outputs: [data/integrated/integrated_full.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_full.csv), [data/integrated/integrated_matched.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_matched.csv), [data/integrated/unmatched.csv](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/unmatched.csv).

## Findings

After cleaning and integrating the three datasets, we used [analyze.py](https://github.com/shafeez199/is477-final-project/blob/main/analyze.py) to calculate summary statistics, correlations, and outliers and produce visualizations. Across the available observations for each measure, the average gross tertiary enrollment ratio was 51.46% (1,018 observations), the average unemployment rate was 7.56% (1,007 observations), and the average tertiary educational attainment rate was 37.68% (48 observations). See [summary_statistics.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/summary_statistics.csv).

### Research Question 1: Is there a correlation between higher education rates and lower unemployment rates?

The Pearson correlation between tertiary enrollment and unemployment was -0.094 across 746 matched country-year records from 2017 to 2025, indicating a weak negative linear relationship. Figure 1 illustrates the spread of the 91 matched observations in 2023 and shows that countries with similar enrollment ratios can have very different unemployment rates.

Tertiary educational attainment and unemployment had a Pearson correlation of -0.397 across 48 observations. This is a more pronounced negative association, but the OECD reference year is unverified and 2023 was used as a placeholder. The samples also differ, so the coefficients cannot establish that attainment is a better predictor than enrollment. See [correlations.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/correlations.csv).

![Figure 1. Tertiary enrollment and unemployment in 2023.](results/enrollment_vs_unemployment.png)

*Figure 1. Tertiary enrollment and unemployment in 2023.* ([View original figure](https://github.com/shafeez199/is477-final-project/blob/main/results/enrollment_vs_unemployment.png))

### Research Question 2: Has this relationship changed over the past decade?

Figure 2 shows that the correlation between tertiary enrollment and unemployment was near zero or weakly negative from 2017 to 2024. The most negative coefficient in this period was -0.149 in 2022.

The coefficient rose to 0.665 in 2025. However, the number of matched countries decreased from 98 in 2017 to eight in 2025. The small sample and changing country coverage make it difficult to determine whether the positive coefficient represents a genuine change in the relationship. See [correlations_by_year.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/correlations_by_year.csv).

![Figure 2. Pearson correlation between enrollment and unemployment by year.](results/correlation_by_year.png)

*Figure 2. Pearson correlation between enrollment and unemployment by year.* ([View original figure](https://github.com/shafeez199/is477-final-project/blob/main/results/correlation_by_year.png))

### Research Question 3: How does college enrollment in the United States compare with other countries?

Based on Figure 3, the United States had a higher gross tertiary enrollment rate between 2017 and 2022, compared to the median of other reporting countries. However, U.S. enrollment decreased from 88.17% to 79.36%, while the median of other reporting countries enrollment rate increased from 49.15% to 55.06%. The difference narrowed from 39.02 to 24.30 percentage points. See [us_comparison.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/us_comparison.csv).

![Figure 3. U.S. tertiary enrollment compared with the median of other reporting countries.](results/us_enrollment_comparison.png)

*Figure 3. U.S. tertiary enrollment compared with the median of other reporting countries.* ([View original figure](https://github.com/shafeez199/is477-final-project/blob/main/results/us_enrollment_comparison.png))

### Research Question 4: Can we identify countries that stand out as outliers?

Using the 1.5 × interquartile range rule on the matched 2023 observations, we identified several countries with unusually high unemployment rates. For example, these include countries like South Africa at 32.38%, Jordan at 21.98%, and Ukraine at 19.07%. Georgia and Tunisia were also outliers, and had an unemployment rate of 16.40%. The most interesting finding from this data set was that Greece was identified as a high-enrollment outlier, with a gross enrollment rate of 165.11%. Gross enrollment can exceed 100%, so Greece’s value is not automatically an error. See [outliers_2023.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/outliers_2023.csv).

Our analysis suggests a negative association between higher education and unemployment, although the enrollment correlation is weak and the attainment result is provisional. These country-level results do not establish a causal relationship. Other socioeconomic factors may influence education and employment outcomes. The enrollment and unemployment analysis includes multiple observations for the same country, so the pooled coefficient should be interpreted as a descriptive association rather than evidence about independent individuals. In addition, the U.S. comparison uses all countries with reported enrollment in each year, rather than a fixed group of countries, and the median is not weighted by population.

## Future work

Throughout this project, we learned how important data quality, consistency, and documentation are when working with multiple datasets. Although our three datasets were related to higher education and unemployment, each organization collected and presented its data differently. Before we could answer our research questions, we had to understand what each dataset measured and determine whether the variables could reasonably be compared. One of the most important lessons from this project was that having a large amount of data does not necessarily mean that the data is complete or suitable for answering a particular research question.

One area of improvement for future work would be increasing the number of countries and years included in our analysis. Although the integrated dataset contained 1,279 country-year observations, only 746 contained both tertiary enrollment and unemployment measurements. This limited the number of observations that we could use to calculate correlations between the two variables. This limitation was especially apparent when analyzing changes in correlation over time. In 2017, we had 98 matched country observations, whereas in 2025, we only had eight. The correlation coefficient increased to 0.665 in 2025, which was considerably different from the weak negative correlations observed in previous years. However, because of the smaller sample size, we cannot confidently conclude that this represents an actual change in the relationship between higher education and unemployment.

In the future, we could incorporate updated datasets as more countries report their enrollment measurements. Another approach would be to conduct a separate analysis using only countries that have complete measurements throughout the selected time period. This would allow us to compare the same countries across multiple years and determine whether changes in correlation are due to changes in the relationship between the variables or differences in which countries are represented.

Another limitation of our project was the difference between educational attainment and tertiary enrollment. The World Bank dataset measures the number of students enrolled in tertiary education relative to the population of the official tertiary education age group. In comparison, the OECD dataset measures the percentage of adults between the ages of 25 and 64 who have completed different levels of education. While both variables relate to higher education, they represent different populations and educational outcomes. Our analysis found a correlation coefficient of -0.094 between tertiary enrollment and unemployment and a stronger negative correlation of -0.397 between tertiary educational attainment and unemployment. This raises an interesting question about whether completing higher education has a stronger relationship with employment outcomes than simply being enrolled. However, these correlations were calculated using different samples, and the reference year for the OECD dataset was not confirmed. For future research, we would like to obtain educational attainment data spanning multiple years and verify the reference year of the existing OECD dataset.

Our current methodology primarily focused on Pearson correlation coefficients, summary statistics, and data visualizations. While these methods helped us identify relationships and patterns, they do not account for other variables that may influence unemployment rates. Future work could incorporate additional socioeconomic variables such as GDP per capita, inflation, and economic growth. Including these variables in a multiple regression model could help us better understand the relationship between education and unemployment while accounting for other differences between countries.

We could also investigate whether there is a delayed relationship between tertiary enrollment and unemployment. For example, an increase in tertiary enrollment may not immediately result in a change in unemployment because students typically spend several years completing their education before entering the workforce. Comparing enrollment rates with unemployment rates several years later could provide another perspective on the relationship between these variables. Additionally, future analysis could include Spearman correlation coefficients and comparisons with and without identified outliers to determine how much individual countries influence our results.

Our findings also introduced several additional research questions. One question is whether the relationship between higher education and unemployment differs between developed and developing countries. Countries have different educational systems and labor markets, which may affect the employment opportunities available to individuals after graduation. Another question is whether certain fields of study are associated with lower unemployment rates. Our current datasets do not distinguish between different degrees or areas of study, so incorporating this information could provide a more detailed understanding of employment outcomes.

Finally, our original motivation was to understand whether pursuing higher education is a worthwhile investment. Although our country-level analysis provides some insight into this question, it does not account for individual salaries, tuition costs, student debt, or employment opportunities after graduation. Incorporating individual-level data and financial outcomes could help us better evaluate the economic benefits of pursuing higher education and more directly address the original motivation behind our project.

## Challenges

One of the main challenges we encountered during this project was finding datasets that could be integrated to answer our research questions. Although the IMF, OECD, and World Bank provided publicly available data related to education and unemployment, the datasets differed in their geographic coverage, temporal coverage, and structure. The IMF dataset contained unemployment measurements from 2017 to 2026, while the World Bank dataset contained tertiary enrollment measurements from 1960 to 2025. The OECD dataset only contained one observation per country and did not include a reference-year column. To address these differences, we narrowed our analysis to 2017–2025 and temporarily assigned 2023 to the OECD observations for integration purposes. However, the actual reference year still needs to be verified.

Another challenge was standardizing the country names across all three datasets. Each organization used different naming conventions, which created difficulties when joining the datasets. For example, some datasets used “Czech Republic,” while others used “Czechia.” We addressed this issue by using the World Bank's country naming conventions as a reference and applying transformations in OpenRefine. We also had to restructure the IMF and World Bank datasets from a wide format into a long format so that each observation could be identified by country and year.

We encountered additional challenges with missing values and inconsistent measurements. The World Bank dataset contained a large number of missing enrollment measurements, while the OECD dataset contained incomplete educational attainment percentages for Japan and Peru. Rather than replacing these values without supporting information, we retained the OECD observations and created a quality flag to document the inconsistencies. After integration, 533 of our 1,279 observations were missing either an unemployment or tertiary enrollment measurement. To address this, we created separate files containing the matched and unmatched observations. This allowed us to conduct our correlation analysis using observations that contained both measurements while preserving the remaining data for transparency.

Developing a reproducible workflow was another challenge because our original cleaning and integration processes involved multiple tools. We initially used OpenRefine for data cleaning and Jupyter Notebook for data integration. Although these tools were useful for examining and transforming the data, connecting them into one automated process required additional work. Some of our earlier cleaning scripts also produced files with different naming conventions and structures than the files expected by our integration notebook. To address this, the automated workflow was organized into separate stages for data acquisition, profiling, cleaning, integration, quality assessment, and analysis. We also incorporated SHA-256 checksums to verify the original datasets and developed quality assessment checks to ensure that the regenerated datasets matched our previously reviewed files.

Another challenge was interpreting our results without drawing conclusions that were not supported by the data. While we originally expected countries with higher education rates to have lower unemployment rates, the correlation between tertiary enrollment and unemployment was relatively weak. We also had to consider that our data was aggregated at the country level. A relationship between a country's educational attainment and unemployment rate does not necessarily mean that an individual with a college degree is less likely to experience unemployment. We addressed this challenge by distinguishing between correlation and causation and acknowledging the limitations of our datasets when presenting our findings.

## Reproducing

To ensure that our project is reproducible, we organized our GitHub repository into separate files and folders representing each stage of the data processing workflow. Our automated workflow is designed to allow users to reproduce the data acquisition, cleaning, integration, quality assessments, statistical analyses, and visualizations presented in this report.

**1.** Download or clone the [project repository](https://github.com/shafeez199/is477-final-project). From a terminal, run:

```bash
git clone https://github.com/shafeez199/is477-final-project.git
cd is477-final-project
```

All remaining commands should be executed from the root directory of the project repository.

**2.** Use Python 3.14.2, as specified in [python-version.txt](https://github.com/shafeez199/is477-final-project/blob/main/python-version.txt). Install pandas (3.1.2) and matplotlib (3.11.2) from [requirements.txt](https://github.com/shafeez199/is477-final-project/blob/main/requirements.txt) using the following command:

```bash
python -m pip install -r requirements.txt
```

Specifying package versions helps maintain consistency across different environments and reduces the possibility of differences in the generated results.

**3.** The [acquisition script](https://github.com/shafeez199/is477-final-project/blob/main/scripts/acquire.py) downloads the original project extracts from a pinned GitHub commit and verifies each file using its SHA-256 checksum. No manual download is required. The source extracts are [IMF raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/IMF%20raw%20data.csv), [OECD Raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/OECD%20Raw%20data.csv), [World Bank Group Raw data.csv](https://github.com/shafeez199/is477-final-project/blob/main/World%20Bank%20Group%20Raw%20data.csv).

**4.** Execute the automated workflow with the following command:

```bash
python run_all.py
```

The [run_all.py](https://github.com/shafeez199/is477-final-project/blob/main/run_all.py) script runs the stages in order:

| Workflow Stage | Description |
| --- | --- |
| [Data Acquisition](https://github.com/shafeez199/is477-final-project/blob/main/scripts/acquire.py) | Downloads and verifies the three original datasets. |
| [Data Profiling](https://github.com/shafeez199/is477-final-project/blob/main/scripts/profile.py) | Examines missing measurements, duplicate country identifiers, and year coverage. |
| [Data Cleaning](https://github.com/shafeez199/is477-final-project/blob/main/scripts/clean.py) | Standardizes country names, removes aggregate groups, and restructures the datasets. |
| [Data Integration](https://github.com/shafeez199/is477-final-project/blob/main/scripts/integrate.py) | Joins the datasets using country and year as shared identifiers. |
| [Quality Assessment](https://github.com/shafeez199/is477-final-project/blob/main/scripts/assess.py) | Checks for duplicate records, missing identifiers, and consistency with previously reviewed datasets. |
| [Data Analysis and Visualization](https://github.com/shafeez199/is477-final-project/blob/main/analyze.py) | Calculates summary statistics and correlations, identifies outliers, and generates visualizations. |

Additional workflow information: [WORKFLOW.md](https://github.com/shafeez199/is477-final-project/blob/main/WORKFLOW.md).

**5.** Review the regenerated outputs in the build directory. The existing results are also stored in the repository.

| Directory | Description |
| --- | --- |
| build/raw/ | Downloaded and verified original datasets |
| build/data/cleaned/ | Cleaned versions of the three datasets |
| build/data/integrated/ | Full, matched, and unmatched integrated datasets |
| build/results/ | Statistical results, visualizations, and quality assessment outputs |

Saved analysis and quality assessment tables: [summary_statistics.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/summary_statistics.csv), [correlations.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/correlations.csv), [correlations_by_year.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/correlations_by_year.csv), [outliers_2023.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/outliers_2023.csv), [us_comparison.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/us_comparison.csv), [raw_profile.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/raw_profile.csv), [integration_qa.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/integration_qa.csv).

Saved visualizations: [enrollment_vs_unemployment.png](https://github.com/shafeez199/is477-final-project/blob/main/results/enrollment_vs_unemployment.png), [correlation_by_year.png](https://github.com/shafeez199/is477-final-project/blob/main/results/correlation_by_year.png), [us_enrollment_comparison.png](https://github.com/shafeez199/is477-final-project/blob/main/results/us_enrollment_comparison.png).

**6.** Verify the regenerated datasets against the reviewed milestone files. The [assessment script](https://github.com/shafeez199/is477-final-project/blob/main/scripts/assess.py) checks for missing country-year identifiers and duplicates and compares the rebuilt tables with the milestone files. The saved [integration_qa.csv](https://github.com/shafeez199/is477-final-project/blob/main/results/integration_qa.csv) records the following expected counts:

| Dataset | Number of Observations |
| --- | --- |
| [Cleaned IMF Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/imf_clean.csv) | 1,007 |
| [Cleaned OECD Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/oecd_clean.csv) | 48 |
| [Cleaned World Bank Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/cleaned/worldbank_clean.csv) | 1,018 |
| [Full Integrated Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_full.csv) | 1,279 |
| [Matched Integrated Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/integrated_matched.csv) | 746 |
| [Unmatched Integrated Dataset](https://github.com/shafeez199/is477-final-project/blob/main/data/integrated/unmatched.csv) | 533 |

### Additional project documentation

The [data documentation](https://github.com/shafeez199/is477-final-project/blob/main/DATA_DOCUMENTATION.md) describes the sources, reuse terms, repository organization, and naming conventions. The [data dictionary](https://github.com/shafeez199/is477-final-project/blob/main/metadata/codebook.md) defines the variables and data types; the [machine-readable metadata](https://github.com/shafeez199/is477-final-project/blob/main/metadata/dataset.jsonld) describes the dataset in a structured format. The OpenRefine operation histories ([IMF](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/imf_history.json), [OECD](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/oecd_history.json), [WORLDBANK](https://github.com/shafeez199/is477-final-project/blob/main/openrefine/worldbank_history.json)) and [integration notebook](https://github.com/shafeez199/is477-final-project/blob/main/integrate.ipynb) preserve the original transformations and joins. The [MIT software license](https://github.com/shafeez199/is477-final-project/blob/main/LICENSE) applies to the original project code; the source datasets retain their own reuse terms.

By providing the original datasets, automated workflow, software dependencies, and documentation of our data processing decisions, we aim to make our project transparent and reproducible.

## References

### Data Sources

International Monetary Fund. (n.d.). World Economic Outlook Database: Unemployment rate [Data set]. [https://data.imf.org/en/Datasets/WEO](https://data.imf.org/en/Datasets/WEO)

Organisation for Economic Co-operation and Development. (n.d.). Education at a Glance: Adult education level [Data set]. [https://www.oecd.org/en/data/indicators/adult-education-level.html](https://www.oecd.org/en/data/indicators/adult-education-level.html)

UNESCO Institute for Statistics. (n.d.). School enrollment, tertiary (% gross) (SE.TER.ENRR) [Data set]. World Bank, World Development Indicators. [https://data.worldbank.org/indicator/SE.TER.ENRR](https://data.worldbank.org/indicator/SE.TER.ENRR)

### Software and Tools

GitHub. (n.d.). GitHub [Software development platform]. [https://github.com/](https://github.com/)

OpenRefine. (n.d.). OpenRefine [Computer software]. [https://openrefine.org/](https://openrefine.org/)

Project Jupyter. (n.d.). Jupyter Notebook [Computer software]. [https://jupyter.org/](https://jupyter.org/)

Python Software Foundation. (n.d.). Python [Computer software]. [https://www.python.org/](https://www.python.org/)

The Matplotlib Development Team. (n.d.). Matplotlib (Version 3.11.2) [Computer software]. [https://matplotlib.org/](https://matplotlib.org/)

The pandas Development Team. (n.d.). pandas (Version 3.1.2) [Computer software]. [https://pandas.pydata.org/](https://pandas.pydata.org/)

### Data Licensing and Terms of Use

Creative Commons. (n.d.). Attribution 4.0 International (CC BY 4.0). [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)

International Monetary Fund. (n.d.). Copyright and terms of use. [https://www.imf.org/en/About/copyright-and-terms](https://www.imf.org/en/About/copyright-and-terms)

Organisation for Economic Co-operation and Development. (n.d.). Terms and conditions. [https://www.oecd.org/en/about/terms-conditions.html](https://www.oecd.org/en/about/terms-conditions.html)
