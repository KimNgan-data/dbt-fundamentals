# Module 05 . Sources

> Done on branch `module-05-Sources`

## What I build
- 'models/staging/jaffle_shop/_src_jaffle_shop.yml': source 'jaffle_shop'('customers','orders') in database 'raw'.
- staging models now rea '{{source('jaffle_shop','...')}}' instead of hard-cored 'raw.jaffle_shop...' 
- lineage now starts from the source tables (green nodes) -> staging -> 'dim_customers' 

## Source freshness
- `orders` uses `loaded_at_field: _etl_loaded_at`, warn after 12 hours, error after 24 hours
- `dbtf source freshness` first returned **Stale** (data loaded once, over 24h ago): the check works as intended
- After reloading `orders` it returned **PASS**

## Gotcha: time zones
- `_etl_loaded_at` was `timestamp` (no time zone). Snowflake stored Los Angeles time, dbt assumed UTC, so data looked ~8 hours older
- Fix: `timestamp_tz` in `setup/snowflake_setup.sql`. The warning is gone and the age is correct

## What I built: Stripe + fct_orders
- 'models/staging/stripe/_src_stripe.yml': source stripe (payment) in database raw, freshness on _batched_at
- 'models/staging/stripe/stg_stripe__payments.sql': renames columns and converts amount from cents to dollars (amount / 100)
- 'models/marts/finance/fct_orders.sql': one row per order, sums only payments with status = 'success'
- 'models/marts/marketing/dim_customers.sql': now reads fct_orders and adds lifetime_value
- lineage now: 2 sources -> 3 staging models -> fct_orders -> dim_customers

## Checks
- dbtf run: 5 models succeeded
- select sum(lifetime_value) from analytics.dbt_tngan.dim_customers; returned 1672
