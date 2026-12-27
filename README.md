# Oil and gas price pass-through to Swiss heating prices

Semester project, Advanced Data Analytics, HEC Lausanne, autumn 2026.
Author: Ugo Ortolini

How fast and how fully do world oil and gas price shocks reach Swiss consumer prices for heating oil and gas, and do prices rise faster than they fall? The 2022 Ukraine and 2026 Iran shocks serve as stress tests.

## Install

    pip install -r requirements.txt

## Run, in this order

| Step | File | Produces |
|---|---|---|
| 1 | `code/01_get_data.py` | raw files in `data/raw/` |
| 2 | `code/02_clean.ipynb` | monthly panel, features and row counts in `data/processed/`, data plots in `figures/` |
| 3 | `code/03_model.ipynb` | regression, forecasts, intervals and robustness results in `data/processed/` |
| 4 | `code/04_figures.ipynb` | figures (PDF) and tables (LaTeX) in `figures/`, copies of those used in the paper in `paper/figures/` |

`code/helpers.py` holds the functions used by more than one notebook. Each notebook runs from top to bottom in a fresh kernel, from the `code/` folder.

Running time, measured on a Windows laptop with 22 logical cores: step 1 under 1 minute, step 2 about 15 seconds, step 3 between 1 and 3 minutes depending on the load of the machine, step 4 about 15 seconds. Step 3 uses up to 8 cores and takes longer with fewer. Running time, measured in the Nuvolos workspace: about 3 minutes in total (get data 1 s, clean 9 s, models 2 min 33 s, figures 7 s), plus the installation of the packages. Tested from a fresh clone on Nuvolos with Python 3.12 and scikit-learn 1.8, and on a laptop with scikit-learn 1.9. The result tables are identical. No GPU or other special resource is needed.

## Paper

The paper is `paper.pdf`. Its source is in `paper/` (SIAM article style): compile `main.tex` with pdflatex and bibtex, or upload the folder to Overleaf.

## Data sources

| Data | Source | Licence |
|---|---|---|
| Swiss consumer energy prices, monthly | Federal Statistical Office, asset 37071054 | OPEN-BY: free use, the source must be cited |
| Swiss consumer price indices, monthly | Federal Statistical Office, asset 37071037 | OPEN-BY: free use, the source must be cited |
| Brent crude, daily | US EIA via FRED, DCOILBRENTEU | Public domain, citation requested |
| Natural gas EU, monthly | IMF via FRED, PNGASEUUSDM | Copyright IMF: downloaded by the script, not stored here |
| USD/CHF, daily | Federal Reserve Board via FRED, DEXSZUS | Public domain, citation requested |
| Swiss VAT and CO2 levy rates | `data/raw/swiss_tax_rates.csv`, entered by hand | Official federal pages, linked in each row |

The gas price is not in this repository. Step 1 downloads it, and step 2 rebuilds the two processed files that contain it (`panel_monthly.csv` and `features_gas.csv`). The IMF may revise the series, so later downloads can differ slightly.

## Presentation

Recording: recording.mp4 in this repository, also at https://youtu.be/ria0lydkt10

## Use of AI tools

See `ai_use.md` and the appendix of the paper.
