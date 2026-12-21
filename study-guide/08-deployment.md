# Module 08 · Triển khai (Deployment)

Thời lượng khoảng 10 phút. Branch: module-08-deployment (PR #9).

## Mục tiêu bài học

- Phân biệt môi trường development và production.
- Biết một job production gồm những bước gì và chạy theo lịch ra sao.
- Build toàn bộ project vào một schema production.

## Lý thuyết

- Development và production dùng cùng một code nhưng khác target: dev ghi vào schema riêng `dbt_<ten_ban>` để thử nghiệm; prod ghi vào schema chính thức (ví dụ dbt_prod) mà dashboard và người dùng đọc.
- Production chỉ chạy code trên nhánh main, tức là code đã qua pull request và review. Mỗi lần merge, lần chạy production kế tiếp sẽ có thay đổi đó.
- Một job production thường chạy dbt source freshness rồi dbt build, theo lịch (ví dụ hằng đêm), và báo cho nhóm khi có lỗi.
- Có hai cách triển khai. Trên dbt platform: kết nối repo GitHub, tạo environment production, tạo job và đặt lịch. Tự điều phối: thêm target prod vào profiles.yml trên máy chủ chạy dbt, rồi gọi dbt build --target prod từ Airflow, Azure Data Factory, Dagster hoặc lịch hệ thống.
- Production dùng tài khoản dịch vụ và mật khẩu riêng, lưu trong biến môi trường hoặc kho bí mật, không dùng tài khoản cá nhân. threads thường đặt cao hơn dev để chạy nhanh hơn.

## Bài thực hành

1. Mở `C:\Users\<ten_ban>\.dbt\profiles.yml` (ngoài repo). Chép nguyên khối dev, dán ngay bên dưới, rồi chỉ đổi ba chỗ: dev thành prod, schema thành dbt_prod, threads thành 8. Các dòng account, user, password, role giữ giống dev; prod: thẳng cột với dev:.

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
    prod:
      type: snowflake
      account: ABCDEFG-XY12345
      user: <user>
      password: "{{ env_var('SNOWFLAKE_PASSWORD') }}"
      role: ACCOUNTADMIN
      warehouse: transforming
      database: analytics
      schema: dbt_prod
      threads: 8
```

2. Chạy lần lượt như một job production:

```powershell
dbtf debug --target prod
dbtf source freshness --target prod
dbtf build --target prod
```

3. debug phải báo All checks passed. freshness có thể báo Stale vì dữ liệu mẫu đã cũ; build phải xanh toàn bộ (5 model và mọi test).
4. Kiểm tra trong Snowflake: có 3 view stg_, 2 table fct_orders và dim_customers, tổng lifetime_value bằng 1672:

```sql
show objects in schema analytics.dbt_prod;
select sum(lifetime_value) from analytics.dbt_prod.dim_customers;
```

## Đưa lên GitHub

1. git checkout main, git pull, rồi git checkout -b module-08-deployment.
2. profiles.yml không đưa lên Git, nên pull request chủ yếu chứa notes/08-deployment.md, cùng setup/snowflake_setup.sql nếu có sửa cột thời gian của bảng payment.
3. git push -u origin HEAD, mở pull request "Module 08 · Deployment", rồi Squash and merge. Đây là module cuối: README hiện 8/8.

## Nội dung cốt lõi

### Ý chính

- Dev và prod khác target, không khác code.
- Production chỉ chạy code đã merge vào main, theo lịch: freshness rồi build.
- Ở production, lỗi freshness là cảnh báo thật: nguồn dữ liệu đã ngừng nạp.

### Lưu ý

- account is empty (dbt1011) khi chạy dbtf debug --target prod: khối prod thiếu account. Chép nguyên khối dev thay vì gõ tay từng dòng.
- prod: và dev: phải thẳng cột; các dòng bên trong thụt lề bằng nhau và chỉ dùng dấu cách, không dùng Tab.
- Freshness báo Stale kèm cảnh báo dbt9002 trên bảng payment: cột _batched_at chưa có múi giờ. Tạo lại bảng với timestamp_tz như bảng orders.
- src refspec ... does not match any khi push: gõ sai tên branch. Xem tên bằng git branch --show-current, hoặc dùng git push -u origin HEAD; đổi tên bằng git branch -m `<ten-moi>`.
