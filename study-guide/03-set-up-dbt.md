# Module 03 · Cài đặt dbt (Set Up dbt)

Thời lượng khoảng 60 phút. Branch: module-03-set-up-dbt (PR #2).

## Mục tiêu bài học

- Nạp dữ liệu mẫu vào Snowflake và tạo nơi để dbt ghi kết quả.
- Cài dbt Fusion và dbt VS Code extension.
- Tạo project dbt trong một Git repository, kết nối với Snowflake và mở đúng cách trong VS Code.

## Lý thuyết

- Snowflake chia dữ liệu thành hai database: raw chứa dữ liệu thô do công cụ nạp đưa vào, dbt chỉ đọc; analytics chứa mọi view và table do dbt tạo ra.
- Warehouse trong Snowflake là tài nguyên tính toán dùng để chạy truy vấn, tách khỏi nơi lưu dữ liệu. Warehouse tự tạm dừng khi không dùng (auto_suspend) nên không tốn credit lúc rảnh.
- Mỗi người phát triển trong một schema riêng, ví dụ `dbt_<ten_ban>`, gọi là môi trường development. Môi trường production ghi vào schema khác (Module 08).
- Một dbt project gồm file dbt_project.yml (tên project, tên profile dùng để kết nối, cấu hình model) và các thư mục models, tests, macros, seeds, snapshots, analyses.
- profiles.yml nằm ngoài project, trong thư mục .dbt của người dùng. File chứa thông tin kết nối: account, user, password, role, warehouse, database, schema, threads. Một profile có thể có nhiều target (ví dụ dev và prod); dòng target cho biết target mặc định.
- Tên profile trong dbt_project.yml phải trùng dòng đầu của profiles.yml. threads là số model dbt chạy song song.
- Mật khẩu không ghi thẳng vào file mà đọc từ biến môi trường bằng {{ env_var('SNOWFLAKE_PASSWORD') }}, nên file cấu hình không làm lộ mật khẩu.
- dbt Fusion là bộ máy chạy dbt thế hệ mới, gọi bằng lệnh dbtf. dbt VS Code extension dùng Fusion để Preview, Compile, vẽ Lineage và báo lỗi ngay khi gõ. Lệnh dbtf debug kiểm tra cấu hình và kết nối.

## Bài thực hành

1. Trong Snowflake, mở một SQL Worksheet, dán script dưới đây rồi bấm Run All (Ctrl+Shift+Enter). Script tạo warehouse, hai database, hai schema và ba bảng thô; bản đầy đủ chạy lại được nhiều lần nằm ở setup/snowflake_setup.sql trong repo.

```sql
create warehouse if not exists transforming;
create database if not exists raw;
create database if not exists analytics;
create schema if not exists raw.jaffle_shop;
create schema if not exists raw.stripe;

create or replace table raw.jaffle_shop.customers (
    id integer,
    first_name varchar,
    last_name varchar
);
copy into raw.jaffle_shop.customers (id, first_name, last_name)
from 's3://dbt-tutorial-public/jaffle_shop_customers.csv'
file_format = (type = 'CSV' field_delimiter = ',' skip_header = 1);

-- _etl_loaded_at ghi thời điểm nạp, dùng cho freshness ở Module 05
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
```

2. Kiểm tra ba bảng đều có dữ liệu:

```sql
select * from raw.jaffle_shop.customers;
select * from raw.jaffle_shop.orders;
select * from raw.stripe.payment;
```

3. Cài dbt Fusion. Trên Windows, chạy lệnh dưới trong PowerShell rồi đóng và mở lại PowerShell:

```powershell
irm https://public.cdn.getdbt.com/fs/install/install.ps1 | iex
```

4. Trên macOS hoặc Linux, chạy lệnh dưới rồi chạy exec $SHELL:

```bash
curl -fsSL https://public.cdn.getdbt.com/fs/install/install.sh | sh -s -- --update
```

5. Kiểm tra bằng dbtf --version. Nếu báo không có lệnh thì thử dbt --version, và dùng tên lệnh chạy được cho cả khóa học.
6. Cài dbt VS Code extension: mở Extensions (Ctrl+Shift+X), tìm dbt, chọn extension của dbt Labs, bấm Install. Sau đó mở Command Palette (Ctrl+Shift+P) → dbt: Register dbt extension, nhập email và bấm đường dẫn xác minh trong hộp thư. Thanh trạng thái dưới cùng hiện dbt Extension là xong.
7. Tạo repo dbt-fundamentals trên GitHub (tích Add a README file), rồi đưa về máy và tạo các thư mục của project:

```powershell
cd C:\Users\<ten_ban>
mkdir dbt-projects
cd dbt-projects
git clone https://github.com/<tai_khoan>/dbt-fundamentals.git
cd dbt-fundamentals
mkdir models, tests, macros, seeds, snapshots, analyses
```

8. Tạo dbt_project.yml ở thư mục gốc:

```yaml
name: 'jaffle_shop'
version: '1.0.0'
profile: 'jaffle_shop'

model-paths: ["models"]
analysis-paths: ["analyses"]
test-paths: ["tests"]
seed-paths: ["seeds"]
macro-paths: ["macros"]
snapshot-paths: ["snapshots"]

clean-targets:
  - "target"
  - "dbt_packages"
```

9. Tạo .gitignore ở thư mục gốc, cùng cấp với dbt_project.yml:

```
target/
dbt_packages/
logs/
```

10. Chạy dbtf init và trả lời: adapter snowflake; account identifier dạng ABCDEFG-XY12345 (Snowflake → tên tài khoản → Account → View account details); user; role ACCOUNTADMIN; database analytics; warehouse transforming; schema `dbt_<ten_ban>`; threads 4.
11. dbtf init ghi thẳng mật khẩu vào `C:\Users\<ten_ban>\.dbt\profiles.yml`. Đổi dòng password sang env_var như dưới, đặt biến SNOWFLAKE_PASSWORD qua Edit environment variables for your account, rồi đóng hẳn và mở lại VS Code:

```yaml
jaffle_shop:
  target: dev
  outputs:
    dev:
      type: snowflake
      account: ABCDEFG-XY12345
      user: <user>
      password: "{{ env_var('SNOWFLAKE_PASSWORD') }}"
      role: ACCOUNTADMIN
      warehouse: transforming
      database: analytics
      schema: dbt_<ten_ban>
      threads: 4
```

12. Chạy dbtf debug; kết quả phải là All checks passed.
13. Trong VS Code: Command Palette → Workspaces: Add Folder to Workspace → chọn dbt-fundamentals → Trust. Mở một file .sql trong models sẽ thấy các nút Preview CTE, Preview File, Compile File.

## Đưa lên GitHub

1. Tạo branch: git checkout -b module-03-set-up-dbt.
2. git add dbt_project.yml .gitignore setup, rồi git commit -m "chore: set up dbt project and Snowflake".
3. Viết notes/03-set-up-dbt.md, commit, rồi git push -u origin HEAD.
4. Mở pull request "Module 03 · Set Up dbt", kiểm tra Files changed không có profiles.yml, target/ hay logs/, rồi Squash and merge.

## Nội dung cốt lõi

### Ý chính

- Dữ liệu thô nằm ở raw và dbt chỉ đọc; kết quả của dbt nằm ở analytics, mỗi người một schema riêng để phát triển.
- dbt_project.yml nằm trong repo; profiles.yml chứa thông tin kết nối và nằm ngoài repo.
- Mật khẩu đọc từ biến môi trường, không ghi vào file nào trên Git.
- dbtf debug là bước kiểm tra đầu tiên mỗi khi có lỗi kết nối.

### Lưu ý

- Ctrl+Enter chỉ chạy câu tại con trỏ; script nhiều câu phải chạy bằng Run All.
- Cột thời điểm nạp dùng timestamp_tz ngay từ đầu. Kiểu timestamp không múi giờ làm freshness ở Module 05 lệch khoảng 8 giờ và gây cảnh báo dbt9002.
- 'dbtf' is not recognized: mở lại Terminal sau khi cài, hoặc dùng lệnh dbt.
- Could not find profile: tên profile trong dbt_project.yml khác dòng đầu của profiles.yml.
- Lỗi đăng nhập Snowflake: kiểm tra account identifier đủ hai phần, role, và tài khoản có bắt MFA hay không.
- Env var required but not provided: chưa đặt biến SNOWFLAKE_PASSWORD, hoặc VS Code được mở từ trước khi đặt.
- Extension chỉ kích hoạt sau khi bấm đường dẫn xác minh trong email. Khi Preview hoặc Lineage bị đứng, chạy Developer: Reload Window.
