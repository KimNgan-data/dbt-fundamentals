# Lỗi đã gặp và lưu ý

Bảng dưới ghi mọi lỗi và tình huống gặp trong khóa học, theo thứ tự module, kèm nguyên nhân và cách đã xử lý.

| Lỗi hoặc tình huống | Module | Nguyên nhân | Cách xử lý |
| --- | --- | --- | --- |
| 'dbtf' is not recognized | 03 | Terminal mở trước khi cài, hoặc bản cài đặt tên lệnh là dbt | Mở lại Terminal; dùng dbt nếu không có dbtf |
| Could not find profile | 03 | Tên profile trong dbt_project.yml khác dòng đầu của profiles.yml | Sửa cho hai tên trùng nhau |
| Lỗi đăng nhập Snowflake | 03 | Sai account identifier (cần dạng ABCDEFG-XY12345), sai role, hoặc tài khoản bắt MFA | Kiểm tra từng giá trị trong profiles.yml, chạy dbtf debug |
| Env var required but not provided | 03, 08 | Chưa đặt biến SNOWFLAKE_PASSWORD, hoặc VS Code mở từ trước khi đặt | Đặt biến qua Edit environment variables for your account, đóng hẳn rồi mở lại VS Code |
| Chỉ một câu SQL chạy trong worksheet | 03 | Ctrl+Enter chỉ chạy câu đang chọn | Dùng Run All (Ctrl+Shift+Enter) |
| Object does not exist | 03–05 | Chưa chạy đủ script nạp dữ liệu, hoặc role không đọc được database raw | Chạy lại setup/snowflake_setup.sql bằng Run All |
| Lineage báo No nodes found, không có nút Preview | 04 | Đang mở file không phải model (ví dụ dbt_project.yml), chưa Add Folder to Workspace, hoặc extension chưa kích hoạt | Mở một file .sql trong models; vẫn lỗi thì Developer: Reload Window |
| +dim_customers không chạy trong ô tìm Lineage | 04 | Ô tìm của Lineage không chạy được với cú pháp chọn + | Dùng lệnh dbtf run -s +dim_customers trong Terminal |
| View customers cũ vẫn còn trong Snowflake | 04 | dbt không tự xóa đối tượng của model đã xóa | drop view `analytics.dbt_<ten_ban>.customers`; |
| Freshness báo Stale (dbt1063) | 05, 08 | Dữ liệu mẫu chỉ nạp một lần; quá 24 giờ thành error (ngày 21/12, orders vẫn là bản nạp từ 18/12) | Đúng thiết kế. Muốn PASS thì nạp lại bảng nguồn |
| Cảnh báo dbt9002, freshness lệch khoảng 8 giờ | 05, 08 | Cột thời gian là timestamp không có múi giờ; Snowflake lưu giờ Los Angeles, dbt hiểu là UTC | Tạo lại bảng với timestamp_tz: orders._etl_loaded_at (05), payment._batched_at (08); sửa luôn setup/snowflake_setup.sql |
| run-operation lỗi tham số trên Windows | 05 | PowerShell xử lý sai dấu nháy kép trong --args | Viết --args theo kiểu YAML, ví dụ --args "{schema_name: jaffle_shop, database_name: raw}" |
| Suýt commit thẳng vào main trên GitHub web | 05 | Hộp commit mặc định chọn Commit directly to the main branch | Bấm Cancel, sửa trong VS Code trên branch; hoặc chọn Create a new branch |
| This commit does not belong to any branch | 05 | Commit cũ bị thay sau git commit --amend và push đè lên branch | Branch vẫn nguyên, bỏ qua thông báo. Không amend commit đã lên main |
| PR #5 báo This branch has conflicts ở notes/05-sources.md | 05 | Mở PR mới từ module-05-sources sau khi branch này đã Squash and merge (PR #4). Squash tạo commit mới nên Git coi file được tạo hai lần | Resolve conflicts trên web, giữ bản của branch, xóa 3 dòng đánh dấu, Mark as resolved → Commit merge |
| Thư mục stripe biến mất sau git pull | 06 | module-06-data-tests được tạo trước khi pull main mới, nên đứng ở commit trước PR #5 | git checkout module-06-data-tests rồi git merge main (Fast-forward) |
| git status chỉ hiện tests/, không hiện tên file | 06 | Thư mục chưa theo dõi được gộp thành một dòng | git status -u để xem từng file; sau git add sẽ hiện đủ tên |
| Test accepted_values thất bại | 06 | status có giá trị return_pending chưa liệt kê (bài cố ý) | Chạy SQL đã biên dịch trong target/compiled để thấy giá trị lạ, rồi thêm vào values |
| Preview không chạy trong thư mục target | 06 | File trong target/compiled không phải model của project | Copy SQL sang file tạm trong models, Preview, rồi xóa file tạm |
| Model bị SKIP khi dbtf build | 06 | Một test phía trước thất bại | Sửa test hoặc dữ liệu, chạy lại dbtf build |
| Commit merge trên main ghi (#6) dù PR là #7 | 06 | Tiêu đề bị sửa tay ở bước Squash and merge | Để nguyên (sửa phải ghi đè lịch sử main); lần sau giữ tiêu đề GitHub điền sẵn |
| account is empty (dbt1011) khi dbtf debug --target prod | 08 | Khối prod trong profiles.yml thiếu giá trị account | Chép nguyên khối dev, chỉ đổi dev → prod, schema → dbt_prod, threads → 8 |
| src refspec module-08-deplayment does not match any | 08 | Gõ sai tên branch khi push | git branch --show-current để xem tên đúng, rồi git push -u origin HEAD; đổi tên bằng git branch -m `<ten-moi>` |

## Lưu ý quan trọng

1. Branch: mỗi phần việc một branch mới, chỉ tạo sau git checkout main và git pull. Không dùng lại branch đã merge.
2. Trước mỗi commit: chạy git branch --show-current và git status. Không commit profiles.yml, target/, logs/.
3. main: không commit thẳng, không amend, không push đè. Mọi thay đổi đi qua pull request, kể cả việc nhỏ như bỏ Module 09 (PR #6).
4. Sau khi merge: git checkout main rồi git pull ngay, vì robot GitHub Actions cũng commit lên main.
5. Tên branch: bắt đầu bằng module-NN- để robot nhận đúng module; branch dọn dẹp không theo module thì đặt tên khác (ví dụ docs-cleanup-notes). Dùng git push -u origin HEAD để khỏi gõ sai tên.
6. Mật khẩu: chỉ nằm trong profiles.yml (ngoài repo) hoặc biến môi trường. Che dòng password khi chụp màn hình; không dán vào chat hay pull request.
7. Dữ liệu thời gian: cột thời điểm nạp dùng timestamp_tz. Freshness Stale với dữ liệu mẫu là bình thường; ở production là dấu hiệu nguồn ngừng nạp.
8. YAML: 2 dấu cách mỗi cấp, không dùng Tab; description có doc() dùng nháy kép ngoài, nháy đơn trong.
9. Ghi chú và pull request: viết tiếng Anh, cùng một cấu trúc (What I built, What I learned, Checks, Gotcha), tên file và code để trong backtick; đổi dòng tương ứng trong notes/README.md thành link.
10. Khi hỏi lỗi: chụp cả dòng lệnh và toàn bộ thông báo lỗi, không chỉ một dòng.
