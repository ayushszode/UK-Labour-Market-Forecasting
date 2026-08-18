# UK Labour Market Forecasting

Interactive Streamlit dashboard for UK labour-market analysis and one-quarter-ahead regional unemployment forecasting using official ONS data.

## Dashboard scope
- 41 quarterly periods
- 15 geographies
- 615 integrated region-quarter rows
- Five forecasting approaches compared
- Selected model: Persistence Baseline
- Validation MAE: 0.347
- Held-out test MAE: 0.432
- 12/12 formal technical tests passed

## Run locally

```bash
python3 -m streamlit run Dashboard/app.py
```

## Deployment entrypoint

`Dashboard/app.py`

The dashboard reads the included integrated dataset, modelling outputs, and technical-test results from this repository.
