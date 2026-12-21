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

<p align="center">
  <a href="#-demo-what-i-built">🎬 Demo</a> ·
  <a href="#-what-i-learned">🧠 What I learned</a> ·
  <a href="#-course-progress">📈 Progress</a>
</p>

## 🎯 What this project covers

- **Sources** – declaring raw tables and checking their freshness
- **Models** – staging and mart layers built with `ref()` and a clear DAG
- **Data tests** – generic (`unique`, `not_null`, `relationships`, `accepted_values`) and singular tests
- **Documentation** – model and column descriptions, and a reusable doc block
- **Deployment** – separate dev and prod targets, the whole project built into a prod schema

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

## 🎬 Demo: what I built

### Results at a glance

| | |
|---|---|
| **Models** | 5: 3 staging views + 2 mart tables |
| **Data tests** | 9 (8 generic + 1 singular), all passing in `dbtf build` |
| **Source freshness** | `orders` and `payment`: warn after 12 hours, error after 24 hours |
| **Environments** | dev → `analytics.dbt_tngan`, prod → `analytics.dbt_prod` |
| **Check value** | `sum(lifetime_value)` in `dim_customers` = **1672** in both dev and prod |

### From raw data to business tables

| Layer | Model | One row per | What it does |
|---|---|---|---|
| Source | `raw.jaffle_shop.customers`, `raw.jaffle_shop.orders`, `raw.stripe.payment` | – | Data exactly as loaded from S3; dbt only reads it |
| Staging | `stg_jaffle_shop__customers` | customer | Renames `id` → `customer_id` |
| Staging | `stg_jaffle_shop__orders` | order | Renames `id` → `order_id`, `user_id` → `customer_id` |
| Staging | `stg_stripe__payments` | payment | Renames columns, converts `amount` from cents to dollars |
| Mart | `fct_orders` | order | Order amount, counting only payments with status `success` |
| Mart | `dim_customers` | customer | First and latest order date, number of orders, lifetime value |

<!-- TODO: add the 4 screenshots to the images/ folder, then delete this comment line and the closing line below

### Screenshots

**1. `dbtf build`: every model and test passes**

![dbtf build output](images/01-dbtf-build.png)

**2. Lineage graph in the dbt VS Code extension**

![Lineage graph](images/02-lineage.png)

**3. Objects dbt created in Snowflake (`ANALYTICS.DBT_PROD`): 3 views and 2 tables**

![Snowflake objects](images/03-snowflake-objects.png)

**4. Final result: top customers by lifetime value**

```sql
select customer_id, first_name, last_name, number_of_orders, lifetime_value
from analytics.dbt_prod.dim_customers
order by lifetime_value desc nulls last
limit 5;
```

![dim_customers result](images/04-dim-customers.png)

-->

## 🧠 What I learned

### Key takeaways

- **dbt is the T in ELT.** Data is loaded into `RAW` first, and dbt transforms it inside the warehouse into `ANALYTICS`. Because source and target are separate, a bad model can never overwrite raw data.
- **A model is just a `select`.** dbt writes the `create view` / `create table` around it and works out the build order from `ref()` and `source()`. With no hard-coded table names, I get the lineage graph for free and the same code runs in dev and prod.
- **Layers keep logic in one place.** Staging models clean each source table once (rename, cast, cents → dollars); marts hold the business logic and build only on staging. If a raw column changes, only one staging model needs fixing.
- **A test is a query that looks for bad rows.** 0 rows returned = pass. Tests write down my assumptions about the data, and `dbtf build` skips downstream models when a test fails, so bad data doesn't reach the marts.
- **Freshness is monitoring, not a test of my code.** A stale source means the loader has stopped. It runs as a separate command and doesn't block the build.
- **Docs live next to the code.** Descriptions sit in the same YAML files as tests, and a doc block lets me write a longer explanation once and reuse it.
- **Same code, different targets.** Dev builds into my own schema, prod into `dbt_prod`. Credentials stay in `profiles.yml` outside the repo, and the password comes from an environment variable.
- **Work like a team.** One branch and one pull request per module gave me small, reviewable changes and a clear history of what I built.

### Problems I hit and how I fixed them

| Problem | Cause | Fix | Lesson |
|---|---|---|---|
| Freshness said the data was ~8 hours older than it really was | `_etl_loaded_at` was `timestamp` without a time zone: Snowflake stored Los Angeles time, dbt read it as UTC | Changed the column to `timestamp_tz` (and later `payment._batched_at` too) | Always store load timestamps with a time zone |
| The `accepted_values` test on `status` failed | The data also contains `return_pending`, which was not in my list | Previewed the compiled test SQL to see the failing rows, then added the value | A failing test can reveal data I didn't know about; the compiled SQL shows why it failed |
| `.gitignore` had no effect (18 files waiting to be committed) | I had created it inside `analyses/` | Moved it to the project root: down to 4 files | A `.gitignore` only covers its own folder; project-wide rules go at the root |
| `dbtf debug --target prod` failed: `account is empty` | The new `prod` block in `profiles.yml` had no `account` | Copied the whole working `dev` block, then changed only the schema and threads | Build a new target from a working one and change as little as possible |

### Next steps

- Run `dbtf build` automatically on every pull request (CI), so tests run before code reaches `main`
- Add tests to the marts and the Stripe source (e.g. `fct_orders.amount` is never negative, accepted payment statuses)
- Learn Jinja and macros, packages such as `dbt_utils`, and incremental models

📂 More detail for each module: [study notes](notes/)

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

## ▶️ How to run

1. Run `setup/snowflake_setup.sql` in a Snowflake worksheet (Run All) to load the raw data
2. Create `~/.dbt/profiles.yml` with a `jaffle_shop` profile; the password comes from `env_var('SNOWFLAKE_PASSWORD')`
3. Run `dbtf debug`, `dbtf source freshness`, then `dbtf build`
4. Production: `dbtf build --target prod` builds everything into `analytics.dbt_prod`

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
