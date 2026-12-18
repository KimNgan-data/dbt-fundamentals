# Module 05 . Sources

> Done on branch 'module-05-Sources'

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

