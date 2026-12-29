# Can teachers trust automated emotion recognition?


**Authors:** Amir Sohel (Shibaura Institute of Technology), Sarbajit Paul Bappy (Daffodil International University), Tipporn Laohakangvalvit (Shibaura Institute of Technology)


## What is where

| Path | Contents |
| --- | --- |
| `analysis/analysis.py` | Computes every number in the paper |
| `analysis/figures.py` | Draws Figures 2 to 10 as 1200 dpi PNG and vector PDF |
| `analysis/tikz_values.py` | Writes the counts that the two TikZ drawings use |
| `analysis/data/` | Extracted data, codes with page references, accuracy, speed, datasets and venues |


## Reproduce the numbers and figures

```bash
cd analysis
pip install -r requirements.txt        # add jupyter to open the notebook
python analysis.py                     # counts, written to results/
python figures.py                      # Figures 2 to 10, written to figures/
```

`analysis.py` and `figures.py` accept `--scope`:

| Scope | Studies | Rule |
| --- | --- | --- |
| `main` (default) | 49 | Deep learning, and at least a stated e-learning purpose |
| `strict` | 31 | Only studies with learner data or an educational setting |
| `all` | 56 | Every study first included |

## Data files

| File | Contents |
| --- | --- |
| `covidence_consensus.csv` | Consensus rows exported from Covidence, unchanged |
| `source_readings.csv` | Notes from reading each paper, with page numbers (AI-assisted) |
| `coding.csv` | One row per study with the codes used in the paper. Edit this file to correct a code |
| `accuracy.csv`, `latency.csv` | Reported accuracy and processing time, with pages |
| `datasets.csv`, `venues.csv` | Benchmark datasets used, and type of publication |
| `world_countries_50m.json` | Country outlines (Natural Earth, public domain, through world-atlas) |

In `coding.csv`, `edu` is yes, mention or no. `split` is `separate`, `overlap` (images or clips split at random, or overlap stated), `unstated` or `na`. `consent` is yes, no or `na` (no learners recorded). `theory` is `design`, `background` or `none`.



## Credits

The PRISMA diagram follows the PRISMA 2020 template (Page et al., 2021, *BMJ*, 372, n71, CC BY 4.0). The LaTeX class is Elsevier's CAS bundle 2.4, under the LaTeX Project Public License.

Funding: JST SPRING, Grant Number JPMJSP2168.
