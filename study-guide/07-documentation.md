# Module 07 · Tài liệu (Documentation)

Thời lượng khoảng 40 phút. Branch: module-07-documentation (PR #8).

## Mục tiêu bài học

- Viết mô tả cho model, cột và source trong YAML.
- Dùng doc block cho nội dung dài và dùng lại được.
- Hiểu tài liệu dbt được tạo ra từ đâu và xem ở đâu.

## Lý thuyết

- Tài liệu nằm ngay trong code: khóa description đặt trong cùng file YAML với test, nên code và tài liệu được cập nhật cùng lúc, trong cùng một pull request.
- Doc block viết trong file .md, giữa {% docs ten %} và {% enddocs %}, chứa được bảng và danh sách. Gọi bằng description: "{{ doc('ten') }}" và dùng lại được ở nhiều cột.
- Từ code và YAML, dbt tạo trang tài liệu gồm mô tả, cột, test và sơ đồ lineage (lệnh dbt docs generate, hoặc trang tài liệu trên dbt platform). VS Code extension hiện chưa tạo trang này.
- Một mô tả tốt trả lời: model là gì, mỗi dòng ứng với cái gì, cột lấy từ đâu và có ràng buộc gì.

## Bài thực hành

1. Tạo models/staging/jaffle_shop/jaffle_shop_docs.md:

```jinja
{% docs order_status %}
One of the following values:
| status         | definition                                       |
|----------------|--------------------------------------------------|
| placed         | Order placed, not yet shipped                    |
| shipped        | Order has been shipped, not yet been delivered   |
| completed      | Order has been received by customers             |
| return_pending | Customer indicated they want to return this item |
| returned       | Item has been returned                           |
{% enddocs %}
```

2. Thêm description cho hai staging model và các cột trong _stg_jaffle_shop.yml, giữ nguyên các test. Cột status dùng doc block:

```yaml
        description: "{{ doc('order_status') }}"
```

3. Thêm description cho source jaffle_shop, bảng customers và cột id trong _src_jaffle_shop.yml.
4. Chạy dbtf build để chắc các file YAML hợp lệ.

## Đưa lên GitHub

1. git checkout main, git pull, rồi git checkout -b module-07-documentation.
2. git add models, commit "docs: add descriptions and order_status doc block"; viết notes/07-documentation.md, commit.
3. git push -u origin HEAD, mở pull request "Module 07 · Documentation", rồi Squash and merge.

## Nội dung cốt lõi

### Ý chính

- Tài liệu là code: viết description ngay cạnh test và review trong pull request.
- Doc block dùng cho nội dung dài, dùng lại ở nhiều nơi.
- Tài liệu giúp người dùng tìm và hiểu dữ liệu, tức giai đoạn Discover của ADLC.

### Lưu ý

- description có doc() phải đặt trong nháy kép bên ngoài, nháy đơn bên trong.
- YAML thụt lề 2 dấu cách mỗi cấp, không dùng phím Tab.
