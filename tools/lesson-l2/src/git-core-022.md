title: GitHub Actions nhập môn: máy tự chạy test
+ https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
+ https://docs.github.com/en/actions/reference/security/secure-use
+ https://github.com/actions/checkout/releases  # v7.0.1, tra 2026-12-22
+ https://github.com/actions/setup-python/releases  # v7.1.0, tra 2026-12-22

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc một file workflow và chỉ ra: khi nào chạy, chạy ở đâu, chạy những gì.
2. Viết workflow chạy test cho mỗi pull request.
3. Tìm bước bị hỏng trong log và tái hiện nó trên máy mình.
4. Giới hạn quyền của workflow và giữ bí mật ngoài file.

# Giải thích

Bài 013 dạy pull request. Người review đọc code, nhưng ai bảo đảm test đã chạy? "Máy tôi chạy được" không đủ. **GitHub Actions** chạy một loạt lệnh trên máy của GitHub mỗi khi có sự kiện, rồi gắn dấu xanh hoặc đỏ vào pull request. Việc chạy test tự động cho mọi thay đổi gọi là
**CI** (continuous integration).

## Bốn tầng

```text
workflow   một file .yml trong .github/workflows/
└─ on      sự kiện nào kích hoạt: push, pull_request, ...
└─ job     một máy ảo mới, trống trơn
   └─ step từng bước, chạy lần lượt
```

- Mỗi bước là `run` (một lệnh) hoặc `uses` (một **action** có sẵn).
- Máy ảo **trống**: chưa có code của bạn. Vì vậy bước đầu tiên gần như luôn là `actions/checkout`.
- Các job chạy song song trên các máy khác nhau; các bước trong một job chạy nối tiếp.

## Xanh hay đỏ do đâu?

Do **mã thoát** của lệnh, như ở bài 020: 0 là ổn, khác 0 là hỏng. Bước hỏng thì các bước sau bị bỏ qua. `exit_codes.sh` mô phỏng điều đó:

@@out exit_codes.sh

# Ví dụ

## Ví dụ mẫu (I Do): chạy test cho mỗi pull request

Dự án nhỏ nằm trong `code/project/`, gồm `price.py` và `test_price.py`. File `.github/workflows/test.yml`:

@@code project/.github/workflows/test.yml

Đọc từng phần:

- `on`: chạy khi có pull request, và khi `main` có commit mới. Chỉ `push` không kèm nhánh thì mỗi lần đẩy lên pull request sẽ chạy hai lần.
- `permissions: contents: read`: token của workflow chỉ được **đọc** repo. Một action xấu có lọt vào cũng không sửa được code.
- `timeout-minutes`: mặc định một job có thể treo rất lâu và tính thời gian của bạn.
- `uses: actions/checkout@v7`: lấy code về. `@v7` là phiên bản của action.
- `"3.14"` nằm trong dấu nháy, lý do ở phần Lỗi hay gặp.
- `run: python -m unittest -v`: đúng lệnh bạn chạy trên máy.

Workflow cần máy của GitHub để chạy, nên `run.sh` của bài này chỉ chạy test của dự án và kiểm tra các khóa bắt buộc trong file `.yml`. Hãy đẩy thư mục `project/` lên một repo thử để thấy nó hoạt động.

### Xem kết quả

1. Đẩy nhánh và mở pull request. Dưới trang có mục kiểm tra tên **Test**.
2. Bị đỏ thì bấm **Details**, mở bước có dấu ✗, đọc **dòng lỗi đầu tiên**.
3. Chạy lại đúng lệnh ở `run` trên máy mình.

Muốn chặn hẳn việc gộp khi test đỏ: **Settings**, **Rules**, tạo ruleset cho `main` và bật **Require status checks to pass**.

## Cùng làm (We Do): thêm kiểm tra cú pháp

Thêm một bước chạy trước test, dừng sớm khi có file lỗi cú pháp:

```yaml
      - name: Check syntax
        ____: python -m compileall -q .
      - name: Run tests
        run: python -m unittest -v
```

1. Điền từ khóa. ____
2. Bước này phải đứng sau bước nào? Vì sao?
3. Nếu nó hỏng, bước test có chạy không?

Đáp án: `run`. Sau `setup-python`, vì cần đúng phiên bản Python. Không: các bước sau bị bỏ qua.

## Tự làm (You Do)

1. Chạy test trên ba phiên bản Python mà không chép job ba lần. Tìm hiểu `strategy.matrix`.
2. Cho phép bấm nút để chạy bằng tay. Tìm sự kiện `workflow_dispatch`.
3. Viết workflow tương tự cho một dự án Node.js: `actions/setup-node`, `npm ci`, `npm test`.

Lời giải bài 1 và 2 (`matrix.yml`):

@@code project/.github/workflows/matrix.yml

Ba job chạy song song, mỗi job một giá trị của `matrix.python-version`.

## Bí mật

Khóa API không bao giờ nằm trong file workflow. Lưu ở **Settings**, **Secrets and variables**, **Actions**, rồi dùng:

```yaml
        env:
          API_KEY: ${{ secrets.API_KEY }}
```

GitHub che giá trị này trong log. Pull request đến từ bản fork **không** nhận được bí mật; đó là chủ ý, để người lạ không lấy được khóa bằng cách sửa code test.

# Lỗi hay gặp

1. **Viết `python-version: 3.10` không có nháy.** YAML đọc nó là số `3.1`. Luôn để phiên bản trong dấu nháy.
2. **Quên `actions/checkout`.** Máy ảo trống nên báo không tìm thấy file.
3. **Thụt lề sai hoặc dùng tab.** YAML chỉ chấp nhận dấu cách; `steps` lệch một bậc là workflow không hợp lệ, và tab **Actions** báo lỗi ở đầu file.
4. **Lệnh hỏng mà vẫn xanh.** `python -m unittest || true` luôn trả về 0. Đừng thêm `|| true` để "cho qua".
5. **Dùng action của người lạ theo tên nhánh hoặc tag.** Chủ action có thể đổi nội dung bất kỳ lúc nào. Với action ngoài `actions/`, ghim bằng id commit đầy đủ.

# Tóm tắt

- Workflow nằm trong `.github/workflows/`, gồm sự kiện, job và các bước.
- Máy ảo trống: `checkout`, cài công cụ, rồi chạy đúng lệnh trên máy bạn.
- Màu xanh hay đỏ do mã thoát.
- Đặt `permissions` tối thiểu, có giới hạn thời gian, bí mật để trong Secrets.

Bài tiếp theo: `023-project-rescue-repo`, dùng mọi thứ của bậc L2 để cứu một repo hỏng.
=====QUIZ
# Quiz: GitHub Actions

Trả lời mà không mở lại bài.

1. Xếp từ lớn tới nhỏ: step, workflow, job. Mỗi thứ là gì?
2. Vì sao gần như workflow nào cũng bắt đầu bằng `actions/checkout`?
3. GitHub quyết định một bước xanh hay đỏ dựa vào đâu?
4. Viết phần `on` để chạy khi có pull request và khi `main` có commit mới.
5. `python-version: 3.10` gây lỗi gì? Sửa.
6. Test đỏ trên GitHub nhưng xanh trên máy bạn. Nêu ba nguyên nhân có thể.
7. Vì sao nên đặt `permissions: contents: read`?
8. Đồng nghiệp ghi khóa API thẳng vào file `.yml` trong repo riêng tư. Khuyên gì?

<details><summary>Đáp án gợi ý</summary>

1. Workflow (một file), job (một máy ảo), step (một lệnh hoặc action).
2. Máy ảo trống, chưa có code của repo.
3. Mã thoát của lệnh.
4. `on:` với `pull_request:` và `push: branches: [main]`.
5. YAML đọc thành số `3.1`. Viết `"3.10"`.
6. Khác phiên bản; quên commit một file; phụ thuộc vào thứ chỉ có trên máy bạn (biến môi trường, múi giờ, dịch vụ đang chạy).
7. Giới hạn thiệt hại nếu một bước bị lợi dụng.
8. Khóa nằm trong lịch sử Git mãi mãi. Thu hồi khóa đó, tạo khóa mới, lưu vào Secrets.

</details>
