<h1 align="center">dbt Fundamentals · Learning Project</h1>

<p align="center">
  <img src="https://img.shields.io/badge/dbt-FF694B?style=flat-square&logo=dbt&logoColor=white" alt="dbt">
  <img src="https://img.shields.io/badge/SQL-336791?style=flat-square" alt="SQL">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
</p>

<p align="center">
  My hands-on project for the <a href="https://learn.getdbt.com/learn/course/dbt-fundamentals-vs-code/">dbt Fundamentals (VS Code)</a> course by dbt Labs:
  turning raw data into tested, documented models with dbt.
</p>

## 🎯 What this project covers

- **Sources** – declaring raw tables and checking their freshness
- **Models** – staging and mart layers built with `ref()` and a clear DAG
- **Data tests** – generic (`unique`, `not_null`, `relationships`, `accepted_values`) and singular tests
- **Documentation** – model and column descriptions, `dbt docs` lineage graph
- **Deployment** – running the project in a production environment

## 🔀 How I work

Every course module is built on its own branch and merged through a pull request, the same way changes ship in an analytics team:

1. Branch off an up-to-date `main`: `git checkout -b module-NN-<topic>`
2. Build the models, sources or tests, run `dbtf build`, and commit in small steps
3. Open a pull request (as a draft while I'm still working on it) describing what I learned, what I built and how I tested it
4. Merge when the module is done

Opening the pull request marks the module as *in progress* and merging it marks it *done*: the progress table below updates itself through GitHub Actions.

📂 [Study notes per module](notes/) · 🔍 [All module pull requests](https://github.com/KimNgan-data/dbt-fundamentals/pulls?q=is%3Apr)

<!--
  Fill this in as you go, e.g.:
  ## 🗂️ Project structure
  models/
    staging/      stg_* models, one per source table
    marts/        fct_* and dim_* models used for analysis
  ## ▶️ How to run
  dbt deps && dbt build
  ## 💡 Key learnings
  - ...
-->

<!-- PROGRESS:START -->
## 📈 Course progress

![Progress](https://img.shields.io/badge/progress-100%25-brightgreen?style=flat-square) ![Modules](https://img.shields.io/badge/modules-8%2F8-blue?style=flat-square)

`████████████████████` **100%** · 8/8 modules · 325/325 min

📘 [dbt Fundamentals (VS Code)](https://learn.getdbt.com/learn/course/dbt-fundamentals-vs-code/) · 🚀 Started 2026-12-17 · 🎉 Completed 2026-12-21

| # | Module | Time | Status | Completed |
|:-:|---|:-:|:-:|:-:|
| 01 | Welcome to dbt Fundamentals | 5 min | ✅ Done | 2026-12-17 |
| 02 | Analytics Development Lifecycle | 30 min | ✅ Done | 2026-12-17 |
| 03 | [Set Up dbt](notes/03-set-up-dbt.md) | 60 min | ✅ Done | 2026-12-17 |
| 04 | [Models](notes/04-models.md) | 60 min | ✅ Done | 2026-12-18 |
| 05 | [Sources](notes/05-sources.md) | 60 min | ✅ Done | 2026-12-18 |
| 06 | [Data Tests](notes/06-data-tests.md) | 60 min | ✅ Done | 2026-12-21 |
| 07 | [Documentation](notes/07-documentation.md) | 40 min | ✅ Done | 2026-12-21 |
| 08 | [Deployment](notes/08-deployment.md) | 10 min | ✅ Done | 2026-12-21 |

**Recent activity** ([full log](LEARNING_LOG.md))

- **2026-12-21** · Module 08 — Deployment · ✅ Done — Merged [PR #9](https://github.com/KimNgan-data/dbt-fundamentals/pull/9): docs: add module 08 deployment
- **2026-12-21** · Module 08 — Deployment · 🟨 In progress — Started in [PR #9](https://github.com/KimNgan-data/dbt-fundamentals/pull/9): docs: add module 08 deployment
- **2026-12-21** · Module 07 — Documentation · ✅ Done — Merged [PR #8](https://github.com/KimNgan-data/dbt-fundamentals/pull/8): Module 07 documentation
- **2026-12-21** · Module 07 — Documentation · 🟨 In progress — Started in [PR #8](https://github.com/KimNgan-data/dbt-fundamentals/pull/8): Module 07 documentation
- **2026-12-21** · Module 06 — Data Tests · ✅ Done — Merged [PR #7](https://github.com/KimNgan-data/dbt-fundamentals/pull/7): Module 06 data tests

<sub>🤖 Auto-updated by GitHub Actions · last change 2026-12-21</sub>
<!-- PROGRESS:END -->
