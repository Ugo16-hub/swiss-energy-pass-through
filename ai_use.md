# AI tools used

Source for the paper's appendix (Requirements 5.2 and 6.6). One line per use.

| Date | Tool | File or section | What it was asked to produce |
|---|---|---|---|
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | topic and proposal | Help to choose the topic and draft the proposal |
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | methods and outline | Plan the methods and the outline of the paper; the student approved the scope and the choices |
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | literature | Search and check the literature |
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | results | Check results and help to word the findings |
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | `paper/main.tex` | Review and rewrite parts of the text |
| 2026-11 to 2026-12-27 | Claude (Anthropic), chat app | presentation | Help to prepare the slides and the script |
| 2026-12-27 | Claude (Anthropic), chat app | video | Cut and merge the student's video recordings and write the subtitles |
| 2026-12-26 | Claude (Anthropic) | repository structure, `README.md`, `code/01_get_data.py` | Set up the repository and write the download script |
| 2026-12-26 | Claude (Anthropic) | `data/raw/` file names, `code/01_get_data.py`, `README.md` | Rename the raw files, update the FSO asset number, fill in the licences given by the student |
| 2026-12-26 | Claude (Anthropic) | cleaning plan for `code/02_clean.ipynb` | Inspect the raw data and propose cleaning choices with alternatives, for the student to decide |
| 2026-12-26 | Claude (Anthropic) | `data/raw/swiss_tax_rates.csv`, `code/01_get_data.py` | Find and open the official VAT and CO2 levy pages, enter the rates, add the FSO price index file to the download script |
| 2026-12-26 | Claude (Anthropic) | `code/02_clean.ipynb`, `code/helpers.py`, `README.md`, `.gitignore` | Write and run the cleaning notebook from the choices approved by the student, with data checks and plots |
| 2026-12-26 | Claude (Anthropic) | plan for `code/03_model.ipynb` | Propose the models and the walk-forward test, for the student to decide |
| 2026-12-27 | Claude (Anthropic) | `code/03_model.ipynb`, `code/helpers.py`, `code/02_clean.ipynb` | Write and run the regression, the walk-forward test of the three models and the robustness checks approved by the student; add a block bootstrap after finding that the Newey-West errors for gas were too small |
| 2026-12-27 | Claude (Anthropic) | `code/04_figures.ipynb` | Write and run the figures and LaTeX tables of the paper |
| 2026-12-27 | Claude (Anthropic) | `code/02_clean.ipynb`, `code/04_figures.ipynb` | Change the size of the figures and the layout of the tables to fit the paper, copy them to `paper/figures/` (no result changed) |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper/references.bib`, `paper.pdf`, `README.md` | Search and read the literature, draft the paper and the reference list, check the numbers against the tables, typeset |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper.pdf`, `code/02_clean.ipynb`, `code/04_figures.ipynb` | Apply the student's list of corrections: impersonal wording, author and year in citations, new introduction and literature section, column header "Treatment", complete declaration of tools |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper.pdf`, `code/02_clean.ipynb`, `code/04_figures.ipynb` | Apply the student's second list of corrections after the student's own edits: figure and table captions, "centimes" instead of "Rp.", less white space around the figures (no result changed) |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper/references.bib`, `paper.pdf` | Open and check the Price Supervisor's report of 2023, add it to the references and insert the student's sentences about it |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper.pdf` | Apply the student's third list of corrections: figures 1 and 2 together, sentences on Ederington et al. and the Price Supervisor, shorter declaration of tools |
| 2026-12-27 | Claude (Anthropic) | `paper/main.tex`, `paper/references.bib`, `paper.pdf` | Final source check: compare the student's sentences on Haliloglu and Berument (2024) with the article, add it to the references, complete the entries of two older articles |
| 2026-12-27 | Claude (Anthropic) | `code/03_model.ipynb`, `paper/main.tex`, `paper.pdf`, `README.md` | Add the check of the early months asked for by the student (speed of rises and falls without the crises, with Newey-West and bootstrap), run it, confirm that no earlier result changed, and add it to Section 6.2 and the conclusion; enter the Nuvolos running time given by the student |
