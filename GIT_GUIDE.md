# Git workflow for the team (Yuvraj + Sheetal)

The marker looks at the commit history, so **each person commits their own files from their own GitHub account**.

## One-time setup (Yuvraj)
1. Create a GitHub repo called `isy503-sentiment` (public, or private with the facilitator added).
2. Settings → Collaborators → add Sheetal.
3. On your laptop:
   ```bash
   git clone https://github.com/<yuvraj-username>/isy503-sentiment.git
   cd isy503-sentiment
   git config user.name "Yuvraj Singh"
   git config user.email "<your github email>"
   ```

## Commit order (suggested)
| # | Who | Files | Commit message |
|---|---|---|---|
| 1 | Yuvraj | `README.md`, `requirements.txt`, `.gitignore` | `Project skeleton and README` |
| 2 | Yuvraj | `src/data_prep.py` | `Data pipeline: loading, cleaning, outliers, encoding, splits` |
| 3 | Sheetal | `src/model.py` | `Bi-LSTM model class` |
| 4 | Sheetal | `src/train.py` | `Training loop, early stopping and evaluation` |
| 5 | Both | `tests/sample_sentences.csv` | `Own test sentences incl. negation and out-of-domain` |
| 6 | Sheetal | `src/predict.py`, `app.py`, `templates/` | `Prediction function, CLI and Flask web app` |
| 7 | Yuvraj | label-audit + spelling parts | `Label audit and spelling correction` |
| 8 | Both | `src/model_transformer.py`, `src/train_transformer.py` | `Re-architect: fine-tuned ELECTRA-small` |
| 9 | Both | `notebooks/`, `artifacts/`, `artifacts_transformer/`, `artifacts_baseline/` | `Colab notebook and trained models` |
| 10 | Both | README results table | `Results and ethics summary` |

Sheetal, once you're added as a collaborator:
```bash
git clone https://github.com/<yuvraj-username>/isy503-sentiment.git
cd isy503-sentiment
git config user.name "Sheetal"
git config user.email "<your github email>"
# add or edit your files, then:
git add src/model.py
git commit -m "Bi-LSTM model class"
git pull --rebase
git push
```

Always `git pull --rebase` before you push. Work on different files at the same time to avoid conflicts.

**Pair programming:** when you work together on one laptop, add the co-author line to the commit message so both names show on GitHub:
```
Label audit and spelling correction

Co-authored-by: Sheetal <sheetal-github-email>
```

Put the GitHub link in both individual reports.
