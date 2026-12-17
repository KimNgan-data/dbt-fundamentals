# Module 03 · Set Up dbt

> ✅ Done · Environment: Snowflake (trial) + VS Code + dbt Fusion CLI (`dbtf`, dbt 2.0.20) + GitHub

## What I set up

```mermaid
flowchart LR
    S3[(dbt Labs public S3<br/>CSV files)] -->|COPY INTO| RAW
    subgraph Snowflake
        RAW[(RAW<br/>jaffle_shop.customers<br/>jaffle_shop.orders<br/>stripe.payment)]
        AN[(ANALYTICS<br/>DBT_TNGAN schema)]
        WH{{TRANSFORMING<br/>warehouse}}
    end
    RAW -->|select| DBT[dbt project<br/>VS Code + dbtf]
    DBT -->|create view / table| AN
    DBT <-->|git push| GH[GitHub repo]
```

| Layer | Object | Purpose |
|---|---|---|
| Compute | `TRANSFORMING` warehouse | Runs every query dbt sends |
| Source data | `RAW.JAFFLE_SHOP.CUSTOMERS`, `RAW.JAFFLE_SHOP.ORDERS`, `RAW.STRIPE.PAYMENT` | Data exactly as loaded. dbt only reads from here |
| Target | `ANALYTICS.DBT_TNGAN` | My development schema, where dbt creates views and tables |

## 1. Snowflake: warehouse, databases, raw tables

Everything is scripted in [`setup/snowflake_setup.sql`](../setup/snowflake_setup.sql), so the environment can be rebuilt any time.

- `create warehouse` → compute, `create database` / `create schema` → storage
- `copy into ... from 's3://...'` bulk-loads a CSV file into a table (`skip_header = 1` skips the header row)
- `_etl_loaded_at` / `_batched_at` default to `current_timestamp`, so every row records when it was loaded. These columns will be used for **source freshness** in Module 05

**Starting over.** To reset the environment, drop the objects and re-run the setup script:

```sql
use role accountadmin;
drop schema if exists analytics.dbt_tngan;   -- only my dbt models
drop database if exists raw;                 -- all source data
drop database if exists analytics;           -- everything dbt built
drop warehouse if exists transforming;
```

## 2. Local development environment

```powershell
# Install the dbt Fusion CLI (Windows PowerShell)
irm https://public.cdn.getdbt.com/fs/install/install.ps1 | iex
dbtf --version
```

- Installed the **dbt** extension in VS Code, then ran `dbt: Register dbt extension` from the Command Palette (`Ctrl+Shift+P`)
- ⚠️ Gotcha: the extension stays inactive until you click the **verification link in the email**, even if the website says to go back to VS Code. When it works, the status bar shows *dbt Extension*

## 3. Project skeleton and Git

```powershell
cd C:\Users\dell\dbt-projects
git clone https://github.com/KimNgan-data/dbt-fundamentals.git
cd dbt-fundamentals
mkdir models, tests, macros, seeds, snapshots, analyses
```

- `dbt_project.yml` defines the project name, the `profile` to use and the folder paths
- `.gitignore` keeps generated files out of Git:

| Ignored | What it is | Why it is ignored |
|---|---|---|
| `target/` | Compiled SQL and run artifacts | dbt regenerates it on every compile / run |
| `dbt_packages/` | Packages installed by `dbtf deps` | Reinstalled from `packages.yml` |
| `logs/` | Run logs | Local only, changes constantly |

⚠️ Gotcha: I first created `.gitignore` inside `analyses/`, so it did nothing. It must sit at the project root, next to `dbt_project.yml`:

```powershell
Move-Item analyses\.gitignore .gitignore
Test-Path .gitignore     # True = it is at the root now
Get-Content .gitignore
```

After the fix, the Source Control count dropped from 18 to 4 files: `target/` and `logs/` were no longer tracked.

## 4. Connecting dbt to Snowflake

`dbtf init` asks for the connection details and writes `~/.dbt/profiles.yml`, **outside the project**, so credentials never reach GitHub:

```yaml
jaffle_shop:                 # must match `profile:` in dbt_project.yml
  target: dev
  outputs:
    dev:
      type: snowflake
      account: <account-identifier>          # Snowflake > Account > View account details
      user: <user>
      password: "{{ env_var('SNOWFLAKE_PASSWORD') }}"   # read from an environment variable, not typed in
      role: ACCOUNTADMIN
      warehouse: transforming
      database: analytics    # the TARGET database (where dbt writes), not raw
      schema: dbt_tngan      # my personal dev schema
      threads: 4
```

```powershell
dbtf debug    # "All checks passed" = connection OK
dbtf deps     # install packages (if packages.yml exists)
dbtf build    # build every model and run every test
```

## Git habits I'm following

- Commit small, working steps with a clear message (e.g. `feat: add staging model for customers`)
- Commit **code I write**: `models/`, `tests/`, `macros/`, `seeds/`, `snapshots/`, `analyses/`, `dbt_project.yml`, `packages.yml`, `.gitignore`, `README.md`
- Never commit: `target/`, `dbt_packages/`, `logs/`, `profiles.yml`, `.env` or anything with passwords or keys
- Tip: type the commit message in the box and press `Ctrl+Enter`. An empty message opens a `COMMIT_EDITMSG` tab that waits for one

## Key takeaways

- dbt does the **T** in ELT: data is loaded first (`RAW`), and dbt transforms it inside the warehouse (`ANALYTICS`)
- Keeping source and target databases separate means a bad model can never overwrite raw data
- Setup as code (SQL script + `dbt_project.yml`) makes the environment reproducible, and secrets stay outside the repo
