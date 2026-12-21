# Module 06 · Kiểm thử dữ liệu (Data Tests)

Thời lượng khoảng 60 phút. Branch: module-06-data-tests (PR #7).

## Mục tiêu bài học

- Viết generic test trong YAML và singular test bằng SQL.
- Kiểm thử cả model lẫn dữ liệu nguồn.
- Dùng dbtf build để chạy model và test theo đúng thứ tự.

## Lý thuyết

- Test trong dbt là một câu select tìm dòng sai. Trả về 0 dòng là đạt; mỗi dòng trả về là một lỗi.
- Generic test có sẵn, khai báo trong YAML dưới từng cột: unique (không trùng), not_null (không rỗng), accepted_values (chỉ nhận các giá trị liệt kê), relationships (giá trị phải tồn tại ở model khác, giống khóa ngoại).
- Cú pháp mới đặt test dưới khóa data_tests, còn tham số của test (values, to, field) đặt dưới khóa arguments.
- Singular test là một file .sql trong thư mục tests, dùng cho quy tắc nghiệp vụ riêng, ví dụ tổng thanh toán của một đơn không được âm.
- Test trên source khai báo trong file _src_*.yml và dùng tên cột gốc (id), giúp phát hiện dữ liệu lỗi ngay ở đầu vào.
- dbtf test chỉ chạy test. dbtf build chạy model, test, seed và snapshot theo DAG; model nào có test thất bại thì các model phía sau bị bỏ qua (SKIP), nên dữ liệu sai không lan xuống dưới.

## Bài thực hành

1. Tạo models/staging/jaffle_shop/_stg_jaffle_shop.yml, ví dụ cho model orders:

```yaml
models:
  - name: stg_jaffle_shop__orders
    columns:
      - name: order_id
        data_tests:
          - unique
          - not_null
      - name: status
        data_tests:
          - accepted_values:
              arguments:
                values: ['placed', 'shipped', 'completed', 'returned']
```

2. Thêm unique và not_null cho customer_id của stg_jaffle_shop__customers, và relationships từ customer_id của orders tới stg_jaffle_shop__customers.
3. Chạy dbtf test: accepted_values thất bại. Mở SQL đã biên dịch trong target/compiled, copy sang một file tạm trong models và Preview để thấy giá trị return_pending. Thêm giá trị này vào values, xóa file tạm và chạy lại.
4. Tạo tests/assert_positive_total_for_payments.sql:

```sql
select order_id, sum(amount) as total_amount
from {{ ref('stg_stripe__payments') }}
group by 1
having total_amount < 0
```

5. Thêm unique và not_null cho cột id của bảng customers trong _src_jaffle_shop.yml, rồi chạy dbtf test -s source:jaffle_shop.
6. Chạy dbtf build cho tới khi mọi model và test đều xanh. Thử bỏ return_pending để thấy fct_orders và dim_customers bị SKIP, rồi thêm lại.

## Đưa lên GitHub

1. git checkout main, git pull, rồi mới git checkout -b module-06-data-tests.
2. git add models tests, commit; viết notes/06-data-tests.md, commit.
3. git push -u origin HEAD, mở pull request "Module 06 · Data Tests" kèm ảnh kết quả dbtf build, rồi Squash and merge.

## Nội dung cốt lõi

### Ý chính

- Test là câu select tìm dòng sai; 0 dòng là đạt.
- Mỗi khóa chính có unique và not_null; cột trạng thái có accepted_values; khóa ngoại có relationships.
- Dùng dbtf build thay cho chạy run rồi test, để lỗi dừng lại đúng chỗ.

### Lưu ý

- Test trên model dùng tên cột sau khi đổi (customer_id); test trên source dùng tên gốc (id).
- accepted_values phân biệt chữ hoa chữ thường và phải liệt kê đủ giá trị.
- git status chỉ hiện tests/ khi cả thư mục là mới; dùng git status -u để xem từng file.
- Tạo branch trước khi pull main mới sẽ thiếu code của module trước (đã gặp: mất thư mục stripe). Sửa bằng git checkout module-06-data-tests rồi git merge main.
- Ở bước Squash and merge, giữ tiêu đề GitHub điền sẵn; sửa tay dễ ghi sai số PR.
