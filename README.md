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
- - **Documentation** – model and column descriptions, and a reusable doc block

## 🔀 How I work

Every course module is built on its own branch and merged through a pull request, the same way changes ship in an analytics team:

1. Branch off an up-to-date `main`: `git checkout -b module-NN-<topic>`
2. Build the models, sources or tests, run `dbtf build`, and commit in small steps
3. Open a pull request (as a draft while I'm still working on it) describing what I learned, what I built and how I tested it
4. Merge when the module is done

Opening the pull request marks the module as *in progress* and merging it marks it *done*: the progress table below updates itself through GitHub Actions.

📂 [Study notes per module](notes/) · 🔍 [All module pull requests](https://github.com/KimNgan-data/dbt-fundamentals/pulls?q=is%3Apr)

## 🗂️ Project structure

```
models/
├── staging/
│   ├── jaffle_shop/
│   │   ├── _src_jaffle_shop.yml        # source, freshness, source tests
│   │   ├── _stg_jaffle_shop.yml        # model tests and descriptions
│   │   ├── jaffle_shop_docs.md         # doc block: order_status
│   │   ├── stg_jaffle_shop__customers.sql
│   │   └── stg_jaffle_shop__orders.sql
│   └── stripe/
│       ├── _src_stripe.yml
│       └── stg_stripe__payments.sql
└── marts/
    ├── finance/fct_orders.sql
    └── marketing/dim_customers.sql
tests/assert_positive_total_for_payments.sql   # singular test
setup/snowflake_setup.sql                       # loads the raw data into Snowflake
```

## 🔗 Lineage

```mermaid
flowchart LR
  c[(jaffle_shop.customers)] --> sc[stg_jaffle_shop__customers]
  o[(jaffle_shop.orders)] --> so[stg_jaffle_shop__orders]
  p[(stripe.payment)] --> sp[stg_stripe__payments]
  so --> f[fct_orders]
  sp --> f
  sc --> d[dim_customers]
  f --> d
```

Staging models are views; marts are tables.

## ▶️ How to run

1. Run `setup/snowflake_setup.sql` in a Snowflake worksheet (Run All) to load the raw data
2. Create `~/.dbt/profiles.yml` with a `jaffle_shop` profile; the password comes from `env_var('SNOWFLAKE_PASSWORD')`
3. Run `dbtf debug`, `dbtf source freshness`, then `dbtf build`
4. Production: `dbtf build --target prod` builds everything into `analytics.dbt_prod`

## ✅ Results

- 5 models (3 staging views, 2 mart tables); `dbtf build` passes with every test green
- Tests: `unique` and `not_null` on keys, `accepted_values` on order status, `relationships` from orders to customers, a singular test on payments, and tests on a source
- Freshness on `orders` and `payment`: warn after 12 hours, error after 24 hours
- `sum(lifetime_value)` in `dim_customers` = **1672**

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
