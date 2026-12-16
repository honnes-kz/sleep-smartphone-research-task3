# \# 5-Minute Pitch

# 

# \## Slide 1 -- 0:00-1:00 (Problem, Gap, RQ)

# University students frequently use smartphones late at night, and poor sleep is common in this population. Prior research links problematic smartphone use to poorer sleep quality, longer sleep onset latency, and daytime fatigue. However, most studies treat smartphone use as a single, monolithic exposure. Few separate late-night gaming from social media scrolling, and fewer still provide a reproducible analysis pipeline on open data.

# 

# So we ask three questions. First, how often and how long do students use phones before sleep? Second, is phone time before sleep associated with sleep duration and subjective sleep quality? Third, do gaming versus social media reasons for sleeping late differ in their association with sleep outcomes?

# 

# \## Slide 2 -- 1:00-2:30 (Methods)

# We conducted a secondary analysis of a public dataset of 2721 college students. We drew a random subsample of 300 respondents with a fixed seed of 42, so the analysis is reproducible.

# 

# Phone time before sleep, sleep hours, sleep quality, bedtime, late-night study frequency, tiredness, and concentration were ordinal variables coded 1 to 5. Gaming and social media were identified through the main reason for sleeping late -- this is a proxy, not a minute-level measurement, and we treat this as a limitation.

# 

# We used descriptive statistics, Spearman rank correlations because the variables are ordinal, and OLS regression with HC3 robust standard errors, controlling for age group, year of study, and late-night study frequency. The full pipeline is in the GitHub repository.

# 

# \## Slide 3 -- 2:30-4:00 (Results)

# Contrary to expectation, we found no statistically significant association between phone time and sleep quality. Spearman rho was 0.032 with p = 0.579, and the OLS coefficient was 0.031 with a 95% confidence interval from -0.107 to 0.169, p = 0.657, controlling for age, year, and late-night study. Sleep duration showed a similar null result: beta = -0.014, p = 0.824. Gaming versus social media reasons did not differ significantly, with p-values above 0.6.

# 

# \## Slide 4 -- 4:00-5:00 (Conclusion, Limitations, Future Work)

# In this random subsample of 300 students, we found no statistically significant association between self-reported late-night phone time and sleep quality or duration. This contrasts with prior meta-analytic evidence. We interpret this as an inconclusive result, not evidence of no effect, given the coarse measurement, cross-sectional design, and modest sample. Limitations include self-report, single ordinal items, no objective sleep stages, and no actigraphy. Future work should use better measurement. The repository, code, and figures are available at the GitHub link.

# 

# Thank you.

