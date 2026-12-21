# Module 05 · Nguồn dữ liệu (Sources)

Thời lượng khoảng 60 phút. Branch: module-05-sources (PR #4 và PR #5).

## Mục tiêu bài học

- Khai báo bảng dữ liệu thô bằng source và dùng hàm source() trong staging model.
- Kiểm tra độ mới của dữ liệu nguồn bằng source freshness.
- Thêm nguồn thứ hai (Stripe) và xây model fct_orders.

## Lý thuyết

- Source là khai báo trong file YAML cho biết dữ liệu thô nằm ở database và schema nào. Staging model đọc nguồn bằng {{ source('ten_source', 'ten_bang') }} thay vì viết raw.jaffle_shop.orders.
- Lợi ích: đổi vị trí dữ liệu chỉ cần sửa một chỗ trong YAML; lineage có node nguồn (màu xanh) nên thấy rõ dữ liệu đi từ đâu; kiểm thử và kiểm tra độ mới được ngay trên nguồn.
- Quy ước: mỗi nguồn một file `_src_<nguồn>.yml`, đặt trong thư mục staging của nguồn đó.
- Freshness: dbt so giá trị mới nhất của cột thời điểm nạp (loaded_at_field) với giờ hiện tại. Quá warn_after thì cảnh báo, quá error_after thì báo lỗi. Freshness chạy bằng lệnh riêng dbtf source freshness; dbtf test và dbtf build không chạy nó.
- fct_orders gộp đơn hàng với thanh toán. Stripe lưu tiền theo cent nên staging chia 100, và chỉ cộng các thanh toán có status = 'success'.
- dim_customers lấy thêm lifetime_value (tổng tiền khách đã trả) từ fct_orders.

## Bài thực hành

1. Tạo models/staging/jaffle_shop/_src_jaffle_shop.yml:

```yaml
sources:
  - name: jaffle_shop
    database: raw
    schema: jaffle_shop
    tables:
      - name: customers
      - name: orders
        config:
          loaded_at_field: _etl_loaded_at
          freshness:
            warn_after: {count: 12, period: hour}
            error_after: {count: 24, period: hour}
```

2. Trong hai staging model, đổi dòng from thành {{ source('jaffle_shop', 'customers') }} và {{ source('jaffle_shop', 'orders') }}. Chạy dbtf run -s staging; Lineage có node nguồn.
3. Chạy dbtf source freshness. Dữ liệu mẫu chỉ nạp một lần nên sau 24 giờ sẽ báo Stale; nạp lại bảng nguồn thì PASS.
4. Tạo models/staging/stripe/_src_stripe.yml cho bảng raw.stripe.payment, với loaded_at_field là _batched_at.
5. Tạo stg_stripe__payments.sql: orderid as order_id, paymentmethod as payment_method, created as created_at, và đổi tiền:

```sql
amount / 100 as amount
```

6. Tạo models/marts/finance/fct_orders.sql: nối stg_jaffle_shop__orders với tổng thanh toán thành công của từng đơn:

```sql
sum(case when status = 'success' then amount end) as amount
```

7. Sửa dim_customers.sql để đọc đơn từ ref('fct_orders') và thêm sum(amount) as lifetime_value.
8. Chạy dbtf run (5 model), rồi kiểm tra trong Snowflake; kết quả phải là 1672:

```sql
select sum(lifetime_value) from analytics.dbt_<ten_ban>.dim_customers;
```

9. Tùy chọn: thêm package dbt-labs/codegen vào packages.yml, chạy dbtf deps, rồi dùng dbtf run-operation generate_source để sinh YAML của source.

## Đưa lên GitHub

1. Mỗi phần việc một branch mới, tạo từ main vừa pull. Phần source và freshness merge qua PR #4; phần Stripe nên làm trên một branch mới thay vì dùng lại branch đã merge.
2. Commit theo từng phần: source và freshness, Stripe staging, fct_orders và dim_customers.
3. Cập nhật notes/05-sources.md trên cùng branch trước khi push, để code và ghi chú nằm chung một pull request.
4. git push -u origin HEAD, mở pull request, rồi Squash and merge.

## Nội dung cốt lõi

### Ý chính

- Chỉ staging model đọc nguồn bằng source(); các model khác dùng ref().
- Freshness cho biết dữ liệu nguồn còn được nạp hay không. Ở production, lỗi freshness là dấu hiệu pipeline nạp dữ liệu đã dừng.
- Xử lý đơn vị và làm sạch một lần ở staging để mọi model phía sau dùng chung.

### Lưu ý

- Cột thời điểm nạp dùng timestamp_tz. Kiểu timestamp không múi giờ gây cảnh báo dbt9002 và làm freshness lệch khoảng 8 giờ.
- Mở pull request mới từ một branch đã Squash and merge sẽ bị xung đột (đã gặp ở PR #5 với notes/05-sources.md). Sửa bằng Resolve conflicts trên GitHub, giữ bản của branch.
- Trên Windows PowerShell, tham số --args của run-operation viết theo kiểu YAML, ví dụ --args "{schema_name: jaffle_shop, database_name: raw}".
- Hộp commit trên GitHub web mặc định chọn Commit directly to the main branch; chọn Create a new branch hoặc sửa trong VS Code trên branch.
