# Module 07 · Documentation

> Done on branch `module-07-documentation`

## What I built
- `models/staging/jaffle_shop/jaffle_shop_docs.md`: doc block `order_status` with a table of every order status
- `models/staging/jaffle_shop/_stg_jaffle_shop.yml`: descriptions for both staging models and their columns; `status` uses `{{ doc('order_status') }}`
- `models/staging/jaffle_shop/_src_jaffle_shop.yml`: descriptions for the `jaffle_shop` source, the `customers` table and its `id` column

## What I learned
- Descriptions live in the same YAML files as tests, so docs stay next to the code
- A doc block (`{% docs %}` ... `{% enddocs %}`) holds longer text such as a table, and can be reused in any `description`
- `description: "{{ doc('order_status') }}"` needs double quotes outside and single quotes inside
- The VS Code extension can't generate the docs site yet

## Checks
- `dbtf build`: no YAML errors, all models and tests succeeded

## Gotcha: quotes in doc()
- None this time <!-- Write the error and how you fixed it, or delete this section -->