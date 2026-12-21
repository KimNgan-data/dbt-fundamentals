# Module 08 · Deployment

> Done on branch `module-08-deployment`

## What I built
- A `prod` target in `profiles.yml` (outside the repo, not committed): schema `dbt_prod`, 8 threads, password from `env_var`
- Built the whole project into `analytics.dbt_prod` with `dbtf build --target prod`

## What I learned
- dev and prod use the same code but different targets: `dbt_tngan` for development, `dbt_prod` for dashboards
- A production job runs from `main`: `source freshness`, then `build`, on a schedule (dbt platform job, Airflow, ADF...)
- Production should use a service account and secrets, never a personal password in the repo

## Checks
- `dbtf debug --target prod`: all checks passed
- `dbtf build --target prod`: all models and tests succeeded
- `analytics.dbt_prod`: 3 staging views, 2 mart tables, `sum(lifetime_value)` = **1672**

## Gotcha: empty account in the prod target
- `dbtf debug --target prod` failed with `AuthenticationFailed (dbt1011)`: `[Snowflake] 260000: account is empty`
- Cause: the new `prod` block in `profiles.yml` had no value for `account`
- Fix: copied the whole `dev` block, then changed only `dev` -> `prod`, `schema` -> `dbt_prod`, `threads` -> `8`. Both `dbtf debug --target prod` and `dbtf debug` passed

## Gotcha: freshness in prod
- `dbtf source freshness --target prod` returned **Stale** (`dbt1063`) for `orders` and `payment`, plus warning `dbt9002` on `payment`
- `dbt9002`: `stripe.payment._batched_at` was still `timestamp` without a time zone. I recreated the table with `timestamp_tz` (same fix as `orders` in Module 05), and both the warning and the `payment` error went away
- `orders` is still stale: the sample data was loaded on 2026-12-18, more than 24 hours ago (`error_after`). This is expected for one-off sample data, so I left it. In real production, this alert would mean the loader has stopped
- Freshness is a separate command, so it did not block `dbtf build --target prod`
