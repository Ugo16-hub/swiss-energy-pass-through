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
| 3 | `code/03_model.ipynb` (to do) | model results in `data/processed/` |
| 4 | `code/04_figures.ipynb` (to do) | figures and tables in `figures/` |

Running time: to be measured in the Nuvolos workspace.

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

Recording: link to be added.

## Use of AI tools

See `ai_use.md` and the appendix of the paper.
