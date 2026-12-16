# Late-Night Smartphone Use and Sleep Quality Among University Students

Secondary analysis of the public dataset **Sleep Patterns of College Students** (N = 2721).

## Research Questions
- RQ1: How often and how long do students use phones before sleep?
- RQ2: Is phone time before sleep associated with sleep duration and subjective sleep quality?
- RQ3: Do gaming vs social media reasons for sleeping late differ in association with sleep outcomes?

## Data
- Source: Mendeley Data, "Sleep Patterns of College Students" (open access)
- Raw file: `data/raw/Sleep_Patterns_Of_College_Students_Responses.csv`
- Subsample: random n = 300, random_state = 42
- Processed: `data/processed/analysis_sample_300.csv`

## Reproduce
    python -m pip install -r requirements.txt
    python -m src.process_data
    python -m src.analyze
    python -m src.visualize

## Outputs
- `outputs/tables/descriptives.csv`
- `outputs/tables/correlations.csv`
- `outputs/tables/regression_quality.txt`
- `outputs/tables/regression_hours.txt`
- `outputs/figures/phone_vs_quality.png`
- `outputs/figures/reason_vs_quality.png`

## Notes
- Ordinal variables coded 1-5.
- Gaming vs social media measured via "main reason for sleeping late" (proxy, not minutes).
- Objective sleep stages (REM / Deep NREM) are NOT available in this dataset.
- Observational secondary analysis; results are associational, not causal.

## Authors
- Alikhan Nurmetov
- Tanirbergen Bekzhan