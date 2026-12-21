# Module 06 · Data Tests

> Done on branch `module-06-data-tests`

## What I built
- `models/staging/jaffle_shop/_stg_jaffle_shop.yml`: `unique` + `not_null` on `customer_id` and `order_id`, `accepted_values` on `status`, `relationships` from orders to customers
- `tests/assert_positive_total_for_payments.sql`: singular test, fails if any order has a negative total payment
- `models/staging/jaffle_shop/_src_jaffle_shop.yml`: `unique` + `not_null` on source `customers.id`

## What I learned
- A test passes when its query returns 0 rows; every returned row is a failure
- Generic tests live in YAML; singular tests are plain SQL files in `tests/`
- On models I test the renamed column (`customer_id`); on sources the raw name (`id`)
- `dbtf build` runs models and tests in lineage order and skips downstream models when a test fails

## Checks
- `dbtf test`: all tests passed
- `dbtf build`: all models and tests succeeded, no SKIP or ERROR

## Gotcha: accepted_values
- `accepted_values` failed at first because `status` also has `return_pending`. I found it by previewing the compiled test SQL, then added the value to the list