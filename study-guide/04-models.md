# Module 04 · Model (Models)

Thời lượng khoảng 60 phút. Branch: module-04-models (PR #3).

## Mục tiêu bài học

- Viết model đầu tiên và hiểu dbt biến câu select thành view hoặc table như thế nào.
- Phân biệt Preview, Compile và Run.
- Chia một model lớn thành staging và marts, nối với nhau bằng ref.
- Cấu hình materialization theo thư mục.

## Lý thuyết

- Model là một file .sql chứa đúng một câu select. Tên file là tên đối tượng dbt tạo ra trong schema của bạn.
- Materialization quyết định dbt tạo gì từ câu select: view (mặc định, không lưu dữ liệu, luôn đọc dữ liệu mới nhất), table (lưu dữ liệu, đọc nhanh, phải chạy lại để cập nhật), ephemeral (không tạo đối tượng, được chèn như CTE vào model dùng nó) và incremental (chỉ thêm phần dữ liệu mới).
- Có hai cách cấu hình materialization: khối {{ config(materialized='table') }} ở đầu file, hoặc theo thư mục trong dbt_project.yml (+materialized: view). Cấu hình trong file được ưu tiên hơn.
- Mô-đun hóa: tách logic thành nhiều model nhỏ, mỗi model làm một việc, để dùng lại và dễ kiểm thử.
- Staging: mỗi model ứng với một bảng nguồn, chỉ đổi tên cột, ép kiểu và làm sạch nhẹ; tên theo dạng `stg_<nguồn>__<bảng>`, có hai dấu gạch dưới.
- Marts: logic nghiệp vụ cho người dùng cuối, gồm fct_ (sự kiện, ví dụ đơn hàng) và dim_ (đối tượng mô tả, ví dụ khách hàng).
- Hàm ref('ten_model') thay cho tên bảng viết cứng. Khi biên dịch, ref được đổi thành database.schema.ten_model của đúng môi trường; dbt dựa vào ref để vẽ DAG (lineage) và chạy model theo đúng thứ tự.
- Preview chạy câu select và hiện kết quả, không tạo gì trong Snowflake. Compile ghi SQL đã biên dịch vào target/compiled. Run (dbtf run) tạo view hoặc table thật.
- Chọn model khi chạy: dbtf run -s ten_model. Dấu + đứng trước (+dim_customers) là chạy kèm mọi model phía trước; đứng sau là chạy kèm mọi model phía sau.

## Bài thực hành

1. Tạo models/customers.sql gồm 4 CTE: customers và orders đọc thẳng từ raw.jaffle_shop, customer_orders gom theo khách (ngày đơn đầu, đơn gần nhất, số đơn), final nối lại bằng left join.
2. Bấm Preview File để xem kết quả, Compile File để xem SQL, rồi chạy dbtf run. Snowflake có view `analytics.dbt_<ten_ban>.customers`.
3. Thêm {{ config(materialized='table') }} vào đầu file, chạy lại dbtf run để thấy view được thay bằng table, rồi xóa dòng này.
4. Tạo models/staging/jaffle_shop/stg_jaffle_shop__customers.sql:

```sql
select
    id as customer_id,
    first_name,
    last_name
from raw.jaffle_shop.customers
```

5. Tạo stg_jaffle_shop__orders.sql theo cùng cách: id as order_id, user_id as customer_id, order_date, status.
6. Tạo models/marts/marketing/dim_customers.sql từ customers.sql, thay hai CTE đầu bằng ref, rồi xóa customers.sql:

```sql
with customers as (
    select * from {{ ref('stg_jaffle_shop__customers') }}
),
orders as (
    select * from {{ ref('stg_jaffle_shop__orders') }}
),
-- customer_orders và final giữ nguyên
```

7. Thêm cấu hình theo thư mục vào cuối dbt_project.yml:

```yaml
models:
  jaffle_shop:
    staging:
      +materialized: view
    marts:
      +materialized: table
```

8. Chạy dbtf run: 3 model thành công. Mở dim_customers.sql và xem Lineage; thử dbtf run -s +dim_customers.
9. Xóa view cũ không còn dùng: drop view `analytics.dbt_<ten_ban>.customers`;

## Đưa lên GitHub

1. git checkout main, git pull, rồi git checkout -b module-04-models.
2. git add models dbt_project.yml, rồi git commit -m "feat: add staging and marts models".
3. Viết notes/04-models.md, commit, rồi git push -u origin HEAD.
4. Mở pull request "Module 04 · Models", kiểm tra Files changed, rồi Squash and merge.

## Nội dung cốt lõi

### Ý chính

- Model là câu select; dbt lo phần create view hoặc create table.
- Giữa các model luôn dùng ref, không viết cứng tên bảng.
- Staging làm sạch từng nguồn, marts chứa logic nghiệp vụ; staging là view, marts là table.
- dbt chạy model theo DAG suy ra từ ref, nên không phải tự sắp thứ tự chạy.

### Lưu ý

- dbt không xóa đối tượng của model đã xóa; phải drop thủ công trong Snowflake.
- Lineage báo No nodes found khi đang mở file không phải model (ví dụ dbt_project.yml): mở một file .sql trong models. Ô tìm của Lineage không chạy với cú pháp +, nên dùng lệnh trong Terminal.
- Đặt tên đúng quy ước (stg_, fct_, dim_) để nhìn tên là biết model thuộc lớp nào.
- Không amend hay push đè commit đã lên main. Commit cũ bị thay sau amend sẽ hiện thông báo This commit does not belong to any branch; branch vẫn nguyên.
