# How we work on GitHub — Group G03

Every member follows these rules each time they push work. The team leader is Niem Vannara (GitHub: Vannara22).

## 1. Never push to `main`
`main` is the version the lecturer sees. All work goes through a **branch** and a **pull request (PR)**. Only the team leader merges pull requests.

## 2. One branch per task
Name it `<checkpoint>-<task>`, in lowercase with hyphens, for example `a3.2-notebook02`, `a3.2-baseline` or `a3.3-evaluation`. Always start from the latest `main`:
```
git checkout main
git pull
git checkout -b a3.2-notebook02
```

## 3. Change only your own files
Each notebook has one owner (see the roles in [docs/team_contributions.md](docs/team_contributions.md)). Do not edit someone else's notebook: two people editing the same notebook cannot be merged safely. If you need a change in a file you do not own, ask its owner. Shared files (`README.md`, `docs/`, `data/README.md`) are changed by the team leader or with the team leader's agreement.

## 4. Check your work before you push
- **Restart and Run All**: the notebook must run from top to bottom with no errors.
- Save it **with outputs**, so plots and tables are visible on GitHub.
- Save figures in `results/figures/`, starting with your notebook number (for example `03_validation_forecasts.png`). Label both axes, with units.
- **Never look at, plot or score the test months (October 2018 – September 2019)** before the model is frozen at A3.3. Fit on training (January 2014 – September 2017); compare models on validation (October 2017 – September 2018).
- Do not change the files in `data/raw/`.

## 5. Commit and push
Start the commit message with the checkpoint, then say what you did. Commit with **your own** GitHub account.
```
git add notebooks/project/03_baseline_forecasting.ipynb results/figures/03_*.png
git commit -m "A3.2: seasonal naive baseline in notebook 03"
git push -u origin a3.2-baseline
```

## 6. Open a pull request
On GitHub click **Compare & pull request**, check that the base is `main`, write what you did and what you checked, then click **Create pull request**. Tell the team leader in the group chat.

No git on your computer? On GitHub use **Add file → Upload files**, then choose **"Create a new branch for this commit and start a pull request"**.

## 7. After the merge
The team leader merges the PR, deletes the branch and adds a row for it to [docs/team_contributions.md](docs/team_contributions.md). Everyone then updates their copy:
```
git checkout main
git pull
```

## 8. Tags: team leader only
A tag marks the exact version the lecturer grades. Only the team leader creates tags, on `main`, after all pull requests for that checkpoint are merged. Never move or delete a tag, and do not create any other tags.

| Tag | When |
|---|---|
| `a3.1` | A3.1 submission, 21 Dec 2026 (done) |
| `a3.2` | A3.2 submission, 25 Dec 2026 |
| `model-freeze` | A3.3: model choice and evaluation protocol frozen, **before** the test months are scored |
| `a3.3` | A3.3 submission, 30 Dec 2026 |
| `a4.1` | Final portfolio, 4 Jan 2027 |

## Never
- push directly to `main`, force-push, or delete other people's branches;
- commit passwords, tokens or personal data;
- commit the separate TSA301 Learning Materials.
