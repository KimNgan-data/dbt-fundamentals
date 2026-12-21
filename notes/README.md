# Study notes · dbt Fundamentals (VS Code)

One file per course module, written as I go. Each module is built on its own branch (`module-NN-<topic>`) and merged
through a pull request, so every notes file comes with the code it describes.

| # | Module | Branch | What I build | Notes |
|:-:|---|---|---|---|
| 01 | Welcome to dbt Fundamentals | – | Course overview | – |
| 02 | Analytics Development Lifecycle | – | Where dbt fits in the ADLC | – |
| 03 | Set Up dbt | `module-03-set-up-dbt` | Snowflake warehouse, `RAW` / `ANALYTICS` databases, raw data loaded from S3, VS Code + dbt Fusion, connection profile | [03-set-up-dbt.md](03-set-up-dbt.md) |
| 04 | Models | `module-04-models` | First model, materializations, staging + marts layers with `ref()` | [04-models.md](04-models.md) |
| 05 | Sources | `module-05-sources` | `sources.yml` for `jaffle_shop` and `stripe`, replace hard-coded `raw.` tables with `{{ source() }}`, freshness on `_etl_loaded_at` | [05-sources.md](05-sources.md) |
| 06 | Data Tests | `module-06-data-tests` | `unique` / `not_null` on primary keys, `accepted_values` on order status, `relationships` orders → customers, one singular test | [06-data-tests.md](06-data-tests.md) |
| 07 | Documentation | `module-07-documentation` | Model and column descriptions, doc blocks, lineage in the docs site | planned |
| 08 | Deployment | `module-08-deployment` | Production environment and a scheduled job | planned |
| 09 | Survey and Next Steps | – | Certificate, retrospective | planned |

The progress table in the [main README](../README.md#-course-progress) updates itself when a module's pull request is opened and merged.
