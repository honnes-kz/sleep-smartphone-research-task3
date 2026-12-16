# Methodology

## Design
Cross-sectional secondary analysis of an open survey dataset.

## Data source
"Sleep Patterns of College Students" (Mendeley Data, open access).

## Sampling
- Original dataset: N = 2721.
- Random subsample: n = 300, seed = 42 (reproducible).
- Subsample drawn after loading the raw CSV.

## Measures
Ordinal variables coded 1-5:
- phone_time_num: <15 min (1) -> >2 h (5)
- sleep_quality_num: Very Poor (1) -> Very Good (5)
- sleep_hours_num: <5 h (1) -> >8 h (5)
- bedtime_num: before 10 PM (1) -> after 4 AM (5)
- study_late_num, tired_num, concentration_num: Never (1) -> Always (5)

Gaming and social media operationalized as binary indicators:
- gaming = 1 if late_reason == "Gaming/Entertainment"
- social = 1 if late_reason == "Phone/Social Media"

This is a proxy, not minutes; acknowledged as a limitation.

## Analysis
1. Descriptive statistics.
2. Spearman rank correlations.
3. OLS regression with HC3 robust standard errors.
4. Figure generation.

## Ethics
Secondary analysis of anonymized public data; no personal identifiers.

## Limitations
- Self-report, cross-sectional.
- No objective sleep stages (REM / Deep NREM).
- Proxy exposure for gaming vs social media.
- Convenience original sample.
- Subsample reduces power.