# AI tools used

Source for the paper's appendix (Requirements 5.2 and 6.6). One line per use.

| Date | Tool | File or section | What it was asked to produce |
|---|---|---|---|
| 2026-12-26 | Claude (Anthropic) | repository structure, `README.md`, `code/01_get_data.py` | Set up the repository and write the download script |
| 2026-12-26 | Claude (Anthropic) | `data/raw/` file names, `code/01_get_data.py`, `README.md` | Rename the raw files, update the FSO asset number, fill in the licences given by the student |
| 2026-12-26 | Claude (Anthropic) | cleaning plan for `code/02_clean.ipynb` | Inspect the raw data and propose cleaning choices with alternatives, for the student to decide |
| 2026-12-26 | Claude (Anthropic) | `data/raw/swiss_tax_rates.csv`, `code/01_get_data.py` | Find and open the official VAT and CO2 levy pages, enter the rates, add the FSO price index file to the download script |
| 2026-12-26 | Claude (Anthropic) | `code/02_clean.ipynb`, `code/helpers.py`, `README.md`, `.gitignore` | Write and run the cleaning notebook from the choices approved by the student, with data checks and plots |
| 2026-12-26 | Claude (Anthropic) | plan for `code/03_model.ipynb` | Propose the models and the walk-forward test, for the student to decide |
| 2026-12-27 | Claude (Anthropic) | `code/03_model.ipynb`, `code/helpers.py`, `code/02_clean.ipynb` | Write and run the regression, the walk-forward test of the three models and the robustness checks approved by the student; add a block bootstrap after finding that the Newey-West errors for gas were too small |
| 2026-12-27 | Claude (Anthropic) | `code/04_figures.ipynb` | Write and run the figures and LaTeX tables of the paper |
