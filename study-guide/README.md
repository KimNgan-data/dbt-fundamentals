# Tổng hợp khóa dbt Fundamentals (VS Code)

Khóa dbt Fundamentals bản VS Code của dbt Labs dạy cách biến dữ liệu thô trong Snowflake thành các model đã kiểm thử và có tài liệu, bằng dbt Fusion và dbt VS Code extension. Mỗi tab con là một module, gồm mục tiêu, lý thuyết, các bước thực hành, cách đưa lên GitHub và phần nội dung cốt lõi.

Code thực hành nằm trong repo https://github.com/KimNgan-data/dbt-fundamentals. Mỗi module làm trên một branch riêng và merge vào main qua pull request.

## Các module

- Module 01 · Welcome to dbt Fundamentals (5 phút): giới thiệu dbt, khóa học và công cụ cần chuẩn bị.
- Module 02 · Analytics Development Lifecycle (30 phút): vòng đời phát triển sản phẩm dữ liệu.
- Module 03 · Set Up dbt (60 phút): nạp dữ liệu vào Snowflake, cài dbt Fusion và VS Code extension, kết nối.
- Module 04 · Models (60 phút): model, materialization, staging và marts, hàm ref.
- Module 05 · Sources (60 phút): source, freshness, nguồn Stripe và fct_orders.
- Module 06 · Data Tests (60 phút): generic test, singular test, test trên source, dbt build.
- Module 07 · Documentation (40 phút): description và doc block.
- Module 08 · Deployment (10 phút): môi trường production và job chạy theo lịch.

Module 09 (Survey and Next Steps) là khảo sát cuối khóa, không có nội dung học nên không có tab riêng.

## Quy trình chung cho mỗi module

1. Xem video của module trên learn.getdbt.com.
2. Cập nhật main rồi mới tạo branch:

```powershell
git checkout main
git pull
git checkout -b module-NN-ten
```

3. Làm phần thực hành, chạy dbtf build cho tới khi mọi model và test đều xanh.
4. Commit từng phần nhỏ, viết ghi chú notes/NN-ten.md trên cùng branch.
5. Push và mở pull request với tiêu đề "Module NN · Tên":

```powershell
git push -u origin HEAD
```

6. Kiểm tra tab Files changed, bấm Squash and merge (giữ tiêu đề GitHub điền sẵn), rồi về máy chạy git checkout main và git pull.

Khi mở pull request, GitHub Actions chuyển module sang In progress trong README; khi merge, module chuyển sang Done.
