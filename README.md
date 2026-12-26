# Oil and gas price pass-through to Swiss heating prices

Semester project, Advanced Data Analytics, HEC Lausanne, autumn 2026.
Author: Firstname Lastname

How fast and how fully do world oil and gas price shocks reach Swiss consumer prices for heating oil and gas, and do prices rise faster than they fall? The 2022 Ukraine and 2026 Iran shocks serve as stress tests.

## Install

    pip install -r requirements.txt

## Run, in this order

| Step | File | Produces |
|---|---|---|
| 1 | `code/01_get_data.py` | raw files in `data/raw/` |
| 2 | `code/02_clean.ipynb` (to do) | monthly panel in `data/processed/` |
| 3 | `code/03_model.ipynb` (to do) | model results in `data/processed/` |
| 4 | `code/04_figures.ipynb` (to do) | figures and tables in `figures/` |

Running time: to be measured in the Nuvolos workspace.

## Data sources

| Data | Source | Licence |
|---|---|---|
| Swiss consumer energy prices, monthly | Federal Statistical Office, asset 36970599 | to confirm |
| Brent crude, daily | US EIA via FRED, DCOILBRENTEU | to confirm |
| Natural gas EU, monthly | IMF via FRED, PNGASEUUSDM | Copyright IMF: downloaded by the script, not stored here |
| USD/CHF, daily | Federal Reserve Board via FRED, DEXSZUS | to confirm |

## Presentation

Recording: link to be added.

## Use of AI tools

See `ai_use.md` and the appendix of the paper.
