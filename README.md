# Task 2 – Deep Learning Final Project: River Flow Forecasting

Forecast the river flow (`cfs`) of the Potomac River (Washington DC) for the **next 5 hours** from the **last 24 hours** of river and weather data, using an LSTM **Encoder–Decoder** without and with **Attention**.

The full explanation of the data, the code and the results is in [`Task2_Explanation.docx`](Task2_Explanation.docx).

## Files

| File | What it is |
|---|---|
| `clean_data.py` | Cleans the raw river file and saves `data/potomac_clean.csv` |
| `Task2_Encoder_Decoder.ipynb` | Main notebook: data preparation, baseline, Model 1 (no attention), Model 2 (attention), 3 runs each, results and plots |
| `Task2_Explanation.docx` | Explanation of everything we did |
| `data/potomac_clean.csv` | Cleaned hourly data, 2000–2024 (211,853 rows × 8 columns) |
| `data/flowdb_2/flowdb_2/01646500_1987-01-01_2024-03-01.csv` | Raw Potomac River file from the FlowDB dataset |

## How to run

1. Install Python 3 with `tensorflow`, `scikit-learn`, `pandas` and `matplotlib`.
2. `python clean_data.py` (creates `data/potomac_clean.csv`; already included).
3. Open `Task2_Encoder_Decoder.ipynb` and run all cells (about 30–40 minutes on a CPU).

## Results (test set, all 5 steps together, average ± std of 3 runs)

| Model | R² | NSE | MAE (cfs) | RMSE (cfs) |
|---|---|---|---|---|
| Baseline (flow stays the same) | 0.9926 | 0.9926 | 269.1 | 854.9 |
| Model 1 – no attention | 0.9960 ± 0.0012 | 0.9958 ± 0.0012 | 217.7 ± 23.5 | 641.5 ± 90.1 |
| Model 2 – attention | 0.9962 ± 0.0008 | 0.9958 ± 0.0011 | 225.8 ± 19.5 | 641.1 ± 81.0 |

## Dataset

[FlowDB Sample](https://www.kaggle.com/datasets/isaacmg/flowdb-sample) on Kaggle (Godfried et al., 2020, arXiv:2012.11154), license GNU AGPL 3.0.
Only the Potomac River file is included in this repository. To download all 34 files (590 MB):

```
kaggle datasets download isaacmg/flowdb-sample -p data --unzip
```
