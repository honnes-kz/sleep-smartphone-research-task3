# Q&A Preparation

## 1. Why secondary data and not primary collection?
Primary data collection with wearables was not feasible within the exam period. Open data allowed a fully reproducible analysis.

## 2. Why n = 300 instead of 2721?
The subsample size was fixed by the assignment. We used a fixed random seed (42) for reproducibility. Full-sample results are in the appendix.

## 3. How did you separate gaming from social media?
Via the "main reason for sleeping late" variable. It is a categorical proxy, not minutes. We acknowledge this as a measurement limitation.

## 4. Why ordinal coding?
Original responses are categorical. Ordinal coding preserves order without assuming equal intervals. Spearman correlations are appropriate.

## 5. Why OLS and not ordinal regression?
OLS with HC3 robust errors is interpretable and robust to heteroscedasticity.

## 6. Did you check multicollinearity?
Yes, VIF for predictors. No severe multicollinearity.

## 7. Can you claim causation?
No. Cross-sectional observational design. Associations only.

## 8. Where are REM and Deep NREM?
The dataset does not include objective sleep stages. Clear limitation and future work.

## 9. What about the gaming vs social media null result?
Inconclusive due to proxy exposure and sample size. Reported transparently.

## 10. Practical implication?
Digital hygiene interventions; screen-time limits before bed; screening for late-night phone use.

## 11. Why is the result null?
The exposure is a single coarse ordinal item, the design is cross-sectional self-report, and the subsample is modest. We interpret it as inconclusive, not as evidence of no effect.

## 12. Did you make a coding error?
No. We verified ordinal mapping: phone time 1 = <15 min, 5 = >2 h; quality 1 = Very Poor, 5 = Very Good. Spearman rho is near zero.

## 13. Does this contradict the literature?
Yes. Prior meta-analyses (Alimoradi et al., 2019; Horwood et al., 2021) find negative associations. Our null result is likely due to measurement and design, not a refutation of prior work.

## 14. What about the full sample?
We can report full-sample results as a robustness check. If the effect appears at N = 2721, the subsample is simply underpowered.