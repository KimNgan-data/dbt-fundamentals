-- =====================================================================
-- One-time Snowflake setup for the dbt Fundamentals course
-- Creates the compute, the raw (source) and analytics (target) databases,
-- and loads the jaffle_shop + stripe sample data from dbt Labs' public S3 bucket.
-- Run it in a Snowflake worksheet. Safe to re-run: objects are created only if
-- missing and the raw tables are rebuilt from scratch.
-- =====================================================================

use role accountadmin;

-- Compute: smallest size, pauses after 60 s idle so a trial account doesn't burn credits
create warehouse if not exists transforming
    warehouse_size = 'XSMALL'
    auto_suspend = 60
    auto_resume = true
    initially_suspended = true;
use warehouse transforming;

-- Storage: RAW = data as loaded (sources), ANALYTICS = where dbt builds models
create database if not exists raw;
create database if not exists analytics;
create schema if not exists raw.jaffle_shop;
create schema if not exists raw.stripe;

-- ---------------------------------------------------------------------
-- jaffle_shop.customers
-- ---------------------------------------------------------------------
create or replace table raw.jaffle_shop.customers (
    id integer,
    first_name varchar,
    last_name varchar
);

copy into raw.jaffle_shop.customers (id, first_name, last_name)
from 's3://dbt-tutorial-public/jaffle_shop_customers.csv'
file_format = (type = 'CSV' field_delimiter = ',' skip_header = 1);

-- ---------------------------------------------------------------------
-- jaffle_shop.orders
-- _etl_loaded_at records the load time; used later for source freshness checks
-- ---------------------------------------------------------------------
create or replace table raw.jaffle_shop.orders (
    id integer,
    user_id integer,
    order_date date,
    status varchar,
    _etl_loaded_at timestamp_tz default current_timestamp
);

copy into raw.jaffle_shop.orders (id, user_id, order_date, status)
from 's3://dbt-tutorial-public/jaffle_shop_orders.csv'
file_format = (type = 'CSV' field_delimiter = ',' skip_header = 1);

-- ---------------------------------------------------------------------
-- stripe.payment
-- ---------------------------------------------------------------------
create or replace table raw.stripe.payment (
    id integer,
    orderid integer,
    paymentmethod varchar,
    status varchar,
    amount integer,
    created date,
    _batched_at timestamp_tz default current_timestamp
);

copy into raw.stripe.payment (id, orderid, paymentmethod, status, amount, created)
from 's3://dbt-tutorial-public/stripe_payments.csv'
file_format = (type = 'CSV' field_delimiter = ',' skip_header = 1);

-- ---------------------------------------------------------------------
-- Sanity check: row counts per table
-- ---------------------------------------------------------------------
select 'jaffle_shop.customers' as table_name, count(*) as row_count from raw.jaffle_shop.customers
union all
select 'jaffle_shop.orders', count(*) from raw.jaffle_shop.orders
union all
select 'stripe.payment', count(*) from raw.stripe.payment;
