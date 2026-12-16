# Data

## Primary source
Sleep Patterns of College Students -- public dataset (Mendeley Data).

## Files
- `raw/Sleep_Patterns_Of_College_Students_Responses.csv` -- original survey responses.
- `processed/analysis_sample_300.csv` -- random subsample (n = 300, seed = 42) with ordinal recodings.

## Variables
| Column | Type | Coding |
|---|---|---|
| age_group | categorical | 17-18, 19-20, 21-22, 23+ |
| year | categorical | 1st Year, 2nd Year, 3rd Year, 4th Year, Other |
| sleep_hours | ordinal 1-5 | <5h, 5-6, 6-7, 7-8, >8 |
| bedtime | ordinal 1-5 | before 10 PM ... after 4 AM |
| phone_time | ordinal 1-5 | <15 min ... >2 h |
| sleep_quality | ordinal 1-5 | Very Poor ... Very Good |
| study_late, tired, concentration | ordinal 1-5 | Never ... Always |
| late_reason | categorical | Academic Work, Gaming/Entertainment, Phone/Social Media, Stress, Other |

## Limitations
- No objective sleep stages (REM / Deep NREM).
- No minutes for gaming vs social media; only main reason for sleeping late.
- Cross-sectional self-report.