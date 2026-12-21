# Module 01 · Giới thiệu khóa học (Welcome to dbt Fundamentals)

Thời lượng khoảng 5 phút. Module mở đầu giới thiệu dbt, nội dung khóa học và các công cụ cần chuẩn bị.

## Mục tiêu bài học

- Biết dbt là gì và nằm ở đâu trong một hệ thống dữ liệu.
- Biết khóa học gồm những module nào và sẽ xây dựng project gì.
- Chuẩn bị đủ tài khoản và phần mềm trước Module 03.

## Lý thuyết

- dbt (data build tool) đảm nhận chữ T (transform) trong ELT: dữ liệu được nạp nguyên trạng vào kho dữ liệu trước, sau đó dbt biến đổi dữ liệu ngay trong kho bằng SQL.
- Mỗi bước biến đổi là một câu select lưu trong file .sql, gọi là model. dbt tự sinh câu lệnh create view hoặc create table, tự xác định thứ tự chạy, chạy kiểm thử và tạo tài liệu.
- dbt đưa cách làm của kỹ sư phần mềm vào phân tích dữ liệu: quản lý phiên bản bằng Git, review code qua pull request, kiểm thử tự động, môi trường phát triển tách khỏi production.
- Người dùng chính của dbt là analytics engineer, vai trò nằm giữa data engineer (đưa dữ liệu vào kho) và data analyst (dùng dữ liệu trả lời câu hỏi kinh doanh).
- Bản VS Code của khóa học dùng dbt Fusion (bộ máy chạy dbt mới, gọi bằng lệnh dbtf) và dbt VS Code extension, kết nối tới Snowflake.
- Dữ liệu mẫu là cửa hàng jaffle_shop (bảng customers, orders) và dữ liệu thanh toán Stripe (bảng payment).

## Bài thực hành

1. Chuẩn bị máy Windows, macOS hoặc Linux có quyền cài phần mềm.
2. Cài Visual Studio Code bản mới nhất.
3. Cài Git (trên Windows là Git for Windows) và tạo tài khoản GitHub.
4. Tạo tài khoản Snowflake dùng thử (bản 30 ngày là đủ cho khóa học).
5. Chuẩn bị một email để đăng ký dbt VS Code extension.

## Đưa lên GitHub

Module này không có code nên không cần branch. Đánh dấu xong bằng Actions → Update learning progress → Run workflow, chọn module 01 và trạng thái done.

## Nội dung cốt lõi

### Ý chính

- dbt không di chuyển dữ liệu; dbt chạy SQL trong kho dữ liệu đã có.
- Model là một câu select; phần create, thứ tự chạy, kiểm thử và tài liệu do dbt lo.
- Kỹ năng của khóa học là nền tảng cho vai trò analytics engineer và data engineer.

### Lưu ý

- Chuẩn bị đủ tài khoản trước khi vào Module 03. Tài khoản Snowflake dùng thử có thời hạn, nên học liền mạch trong khoảng thời gian đó.
