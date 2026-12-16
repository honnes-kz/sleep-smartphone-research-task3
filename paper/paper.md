# \# Late-Night Smartphone Use and Sleep Quality Among University Students: A Secondary Analysis of Survey Data

# 

# \## Abstract

# Late-night smartphone use is common among university students and has been associated with poor sleep in prior literature. We analyzed a random subsample of 300 respondents drawn from a public dataset of 2721 college students to test whether phone time before sleep is associated with sleep duration and subjective sleep quality. Contrary to expectation, we found no statistically significant association between phone time and subjective sleep quality (Spearman rho = 0.032, p = 0.579; OLS beta = 0.031, 95% CI \[-0.107, 0.169], p = 0.657) or sleep duration (rho = 0.011, p = 0.844; beta = -0.014, p = 0.824) after controlling for age group, year of study, and late-night study frequency. Gaming and social media reasons for sleeping late did not differ significantly (p = 0.799 and p = 0.606). We discuss measurement limitations, potential confounding, and the possibility of a genuinely weak effect in this dataset. The pipeline is fully reproducible.

# 

# \## I. Introduction

# University students frequently use smartphones late at night. Prior research links problematic smartphone use to poorer sleep quality, longer sleep onset latency, and daytime fatigue (Alimoradi et al., 2019; Horwood et al., 2021). However, most studies treat smartphone use as a monolithic exposure. Few separate gaming from social media use, and fewer still provide a reproducible analysis pipeline on open data.

# 

# Research questions:

# \- RQ1: How often and how long do students use phones before sleep?

# \- RQ2: Is phone time before sleep associated with total sleep duration and subjective sleep quality?

# \- RQ3: Do gaming vs social media reasons for sleeping late differ in association with sleep outcomes?

# 

# Contributions: (1) reproducible secondary analysis of open data; (2) separate proxy indicators for gaming vs social media; (3) transparent reporting of a null result with discussion of measurement limitations.

# 

# \## II. Related Work

# Alimoradi et al. (2019) showed that internet addiction is associated with sleep problems. Horwood et al. (2021) found that problematic smartphone use is associated with poorer sleep in a large national sample. Kwok et al. (2021) compared gaming and social media but with a small sample (n = 15). Khalaf et al. (2025) modeled social media addiction, sleep quality, and academic engagement via PLS-SEM. Abdullah et al. (2025) and Rahman et al. (2025) reported associations between social media use, FoMO, fatigue, and sleep quality among university students.

# 

# Gap: existing work rarely separates gaming from social media in a single analysis, and even more rarely reports reproducible pipelines on open data. Objective sleep stages are typically unavailable in survey data.

# 

# \## III. Methods

# Design. Cross-sectional secondary analysis.

# 

# Data source. Public dataset "Sleep Patterns of College Students" (Mendeley Data), N = 2721.

# 

# Sample. Random subsample n = 300, seed 42.

# 

# Measures. Ordinal coding (1-5) for phone time, sleep hours, sleep quality, bedtime, late-night study frequency, tiredness, concentration. Binary indicators for gaming and social media from the "main reason for sleeping late" variable.

# 

# Analysis. Descriptive statistics; Spearman correlations; OLS regression with HC3 robust standard errors; controls for age group, year of study, and late-night study frequency.

# 

# Ethics. Secondary analysis of anonymized public data.

# 

# \## IV. Results

# Descriptives. Mean phone time before sleep was 2.57 on the 1-5 ordinal scale; mean sleep quality was 2.89.

# 

# Correlations. Contrary to expectation, phone time before sleep was not significantly associated with sleep quality (Spearman rho = 0.032, p = 0.579) or sleep duration (rho = 0.011, p = 0.844). Point estimates were near zero and slightly positive rather than negative, but confidence intervals span zero.

# 

# Regression. In the sleep quality model, phone time had beta = 0.031 (95% CI \[-0.107, 0.169], p = 0.657). Gaming (beta = -0.062, p = 0.799) and social media (beta = 0.171, p = 0.606) indicators were not significantly different from zero. In the sleep hours model, phone time had beta = -0.014 (p = 0.824).

# 

# Figures. Fig. 1 shows sleep quality across phone-time categories. Fig. 2 shows sleep quality across reason-for-late-sleep categories. Neither shows a clear monotonic pattern.

# 

# \## V. Discussion

# Contrary to prior meta-analytic evidence (Alimoradi et al., 2019; Horwood et al., 2021), we found no statistically significant association between phone time before sleep and subjective sleep quality or sleep duration in this subsample. Point estimates were near zero, and the direction was slightly positive rather than negative, though all confidence intervals include zero.

# 

# Several explanations are possible. First, our exposure is a single ordinal item with five coarse categories; it cannot capture intensity, content, or timing of use with the precision needed to detect small effects. Second, the design is cross-sectional and self-reported; recall bias and reverse causality (students with poor sleep may limit phone use) could attenuate or reverse the observed association. Third, the subsample of 300 may be underpowered to detect small effects (rho < 0.10). Fourth, important confounders such as stress, caffeine, chronotype, and academic workload were unavailable. Fifth, the original dataset was collected in a specific educational and cultural context.

# 

# Gaming versus social media reasons were also inconclusive: the "main reason for sleeping late" variable is a categorical proxy, not a minute-level exposure.

# 

# Limitations. Cross-sectional self-report; single-item exposures; no objective sleep stages (REM / Deep NREM); no actigraphy; convenience original sample; small subsample; potential unmeasured confounding; observational design cannot establish causation.

# 

# Future work should use objective sleep monitoring (actigraphy, polysomnography or validated wearables), longitudinal designs, and minute-level app-category logging.

# 

# \## VI. Conclusion

# In a random subsample of 300 college students, we found no statistically significant association between self-reported late-night phone time and subjective sleep quality or sleep duration. Gaming and social media reasons for sleeping late did not differ. These null findings contrast with prior meta-analytic evidence and highlight the need for more precise measurement and better-controlled designs. Future work should use actigraphy, longitudinal designs, and minute-level app-category logging.

# 

# \## References

# 1\. Alimoradi, Z., et al. (2019). Internet addiction and sleep problems: A systematic review and meta-analysis. Sleep Medicine Reviews, 47, 51-61.

# 2\. Horwood, S., Anglim, J., \& Mallawaarachchi, S. R. (2021). Problematic smartphone use in a large nationally representative sample. Computers in Human Behavior, 122, 106848.

# 3\. Kwok, C., et al. (2021). The effects of internet gaming and social media use on physical activity, sleep, quality of life, and academic performance. Asian Journal of Social Health and Behavior, 4(1), 36-44.

# 4\. Khalaf, M. A. A., et al. (2025). Social media addiction and academic engagement: the role of sleep quality and fatigue. Frontiers in Education, 10, 1614746.

# 5\. Abdullah, R. Y., et al. (2025). Association between social media and sleep quality among university students. Discover Public Health, 22(1), 844.

# 6\. Rahman, M., et al. (2025). Associations between social media addiction, social media fatigue, fear of missing out, and sleep quality. Journal of Health, Population and Nutrition, 44(1), 152.

# 7\. Alshammari, T., et al. (2022). Examining the indirect effect of online gaming on depression via sleep inequality and anxiety. Journal of Clinical Medicine, 11(24), 7293.

# 8\. Siebers, T., et al. (2024). Adolescents' Digital Nightlife. Communication Research. DOI: 10.1177/00936502241276793.

