# Module 02 · Vòng đời phát triển phân tích dữ liệu (Analytics Development Lifecycle)

Thời lượng khoảng 30 phút. Module chỉ có lý thuyết.

## Mục tiêu bài học

- Hiểu vì sao phân tích dữ liệu cần một quy trình làm việc như phát triển phần mềm.
- Nắm 8 giai đoạn của ADLC và biết dbt hỗ trợ những giai đoạn nào.

## Lý thuyết

- ADLC (Analytics Development Lifecycle) là khung quy trình do dbt Labs đề xuất, dựa trên vòng đời phát triển phần mềm (SDLC). Khung này áp dụng cho mọi sản phẩm dữ liệu: pipeline, model, dashboard.
- 8 giai đoạn nối thành một vòng lặp: Plan, Develop, Test, Deploy, Operate, Observe, Discover, Analyze.
- Plan: xác định nhu cầu kinh doanh, cách làm, cách kiểm thử và ảnh hưởng tới các phần phía sau.
- Develop: viết toàn bộ logic dưới dạng code, có quản lý phiên bản và được review.
- Test: kiểm tra dữ liệu và logic tự động trước khi đưa lên production.
- Deploy: đưa thay đổi lên production bằng quy trình tự động, quay lại được phiên bản trước.
- Operate và Observe: chạy theo lịch, theo dõi lỗi, độ mới và chất lượng dữ liệu.
- Discover và Analyze: người dùng tìm được dữ liệu, hiểu ý nghĩa và dùng để phân tích. Câu hỏi mới phát sinh quay lại giai đoạn Plan.
- Trong khóa học: Develop là Module 04 và 05, Test là Module 06, tài liệu phục vụ Discover ở Module 07, Deploy và Operate ở Module 08.

## Bài thực hành

Module này không có bước thực hành.

## Đưa lên GitHub

Không cần branch. Đánh dấu xong bằng Actions → Update learning progress → Run workflow, chọn module 02 và trạng thái done.

## Nội dung cốt lõi

### Ý chính

- Dữ liệu dùng để ra quyết định nên cần được làm như phần mềm: có phiên bản, có kiểm thử, có quy trình triển khai.
- ADLC là vòng lặp, không đi một chiều; điều phát hiện ở giai đoạn sau trở thành kế hoạch mới.
- Cách làm mỗi module một branch, mở pull request, review rồi merge trong repo chính là các giai đoạn Develop, Test và Deploy ở quy mô nhỏ.

### Lưu ý

- Không bắt buộc đi tuần tự qua các giai đoạn. Nhóm nhỏ thường tập trung vào Develop và Deploy; tổ chức chịu nhiều quy định thường chú trọng Test và Observe.
