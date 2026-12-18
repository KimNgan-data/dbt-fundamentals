# Module 04 · Models

> 🟨 In progress on branch `module-04-models`

## ✅ Done so far

### From one model to staging + marts: [`dim_customers.sql`](../models/marts/marketing/dim_customers.sql)
My first model 'customers.sql' was split into 2 staging models and 'dim_customers'.

A model is a `select` statement saved as a `.sql` file. dbt turns it into a view or a table in Snowflake.
The model is written as a chain of CTEs, so each step can be previewed on its own:

| CTE | Role |
|---|---|
| `customers`, `orders` | **Import**: read raw tables and rename columns (`id` → `customer_id`, `user_id` → `customer_id`) |
| `customer_orders` | **Logic**: first and most recent order date, number of orders per customer (`group by`) |
| `final` | **Output**: `left join` customers to their orders, `coalesce(number_of_orders, 0)` for customers with no orders |

### Preview vs compile vs run

| Action | What happens | Creates anything in Snowflake? |
|---|---|---|
| Preview (extension) | Runs the query (or one CTE) and shows the rows | No |
| `dbtf compile` | Renders Jinja into plain SQL in `target/compiled/` | No |
| `dbtf run` | Wraps the select in DDL (`create or replace view ... as select ...`) and runs it | **Yes**: `ANALYTICS.DBT_TNGAN.CUSTOMERS` |

### Materializations

```sql
{{ config(materialized='table') }}   -- first line of the model
```

- Default is **view** (stores only the query; always fresh, but recomputed on every read)
- `materialized='table'` stores the result (faster to query, but must be rebuilt to refresh)
- Switching between them needs no manual cleanup: dbt drops the old object and creates the new one.
  Verified in Snowflake: `CUSTOMERS` changed from view to table and back

## 🚧 Working on now: modular models

Split the single model into layers so logic is reusable and the lineage graph (DAG) is clear:

```
models/
├── staging/jaffle_shop/
│   ├── stg_jaffle_shop__customers.sql   ← one model per source table: rename, cast, light cleaning
│   └── stg_jaffle_shop__orders.sql
└── marts/marketing/
    └── dim_customers.sql                ← business logic, built from staging models with {{ ref() }}
```

## 📝 To do before merging this branch

- [X] `stg_jaffle_shop__customers.sql`
- [X] `stg_jaffle_shop__orders.sql`
- [X] `dim_customers.sql` in `marts/marketing`, selecting from staging models with `{{ ref('...') }}` instead of hard-coded `raw.` tables
- [X] Check the lineage graph (DAG) in the dbt extension
- [X] Set default materializations per folder in `dbt_project.yml` (staging → view, marts → table)
- [X] `dbtf build` passes, objects checked in Snowflake
- [X] Update these notes (and the Module 04 row in [notes/README.md](README.md)), mark the pull request *Ready for review*, and merge it
