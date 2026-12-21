# CLAUDE.md — TSA301 Group G03

Course project: forecast next month's antihistamine (`R06`) sales for one community pharmacy, so the manager can decide how many units to order. Full context: `README.md` and `docs/project_proposal.md`.

## Project facts
- Data: `data/raw/salesdaily.csv` (Kaggle "Pharma sales data", CC BY-NC 4.0). Monthly series = daily `R06` summed by calendar month, October 2019 dropped: 69 months, January 2014 – September 2019. Do not use `salesmonthly.csv` (it does not match the daily file). Never modify `data/raw/`.
- Split (fixed 17 Dec 2026): training 2014-01 to 2017-09, validation 2017-10 to 2018-09, test 2018-10 to 2019-09. Horizon 1 month, rolling origin.
- Never look at, plot or score the test months until model selection is frozen (A3.3, tag `model-freeze`). EDA uses training only; model comparison uses validation only.
- Notebooks: `notebooks/project/01`–`06`, run in order. Owners are listed in `docs/team_contributions.md`.

## Git rules for Claude
The team's rules are below (imported from `CONTRIBUTING.md`). In addition:
- Never commit to `main`. Work on a branch named `<checkpoint>-<task>`, then open a pull request into `main`.
- Do not push, open or merge pull requests, or create, move or delete branches or tags unless the user asks for it in the current conversation.
- Merging pull requests and creating tags are for the team leader (GitHub user `Vannara22`) only. If the git user is someone else, do not merge or tag; tell them to ask the team leader.
- Edit only the files the user owns (see the roles); ask before changing a teammate's notebook or a shared file.
- Before a notebook pull request, run the notebook from top to bottom and make sure it has no errors.
- Start commit messages with the checkpoint, for example `A3.2: ...`.
- After a pull request is merged, add a row for it to `docs/team_contributions.md`.

@CONTRIBUTING.md
