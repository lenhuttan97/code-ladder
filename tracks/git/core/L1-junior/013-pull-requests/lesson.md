---
title: "Pull request và review"
track: git/core
level: L1
prereqs:
  - tracks/git/core/L1-junior/011-fetch-and-pull
  - tracks/git/core/L1-junior/012-commit-messages
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request
  - https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews  # comment, approve, request changes
  - https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue  # Closes #N
  - https://git-scm.com/docs/git-diff  # hai chấm, ba chấm
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Đẩy nhánh lên và mở pull request có mô tả đủ để review.
- Trả lời nhận xét bằng commit mới trên cùng nhánh.
- Cập nhật nhánh khi `main` đã đi trước.
- Dọn nhánh sau khi pull request được gộp.

# Giải thích

Bài 009 tự gộp nhánh vào `main`. Làm việc nhóm thì cần người khác xem trước. **Pull request** (PR) là lời đề nghị: "xin gộp nhánh này vào `main`, mời xem". Đây là tính năng của GitHub (GitLab gọi là merge request), không phải lệnh của Git.

## 1. Một vòng đời

1. Tạo nhánh từ `main` mới nhất, commit.
2. `git push -u origin tên-nhánh`. `-u` gắn nhánh ở máy với nhánh trên máy chủ, từ đó chỉ cần `git push`.
3. Trên GitHub: bấm **Compare & pull request**, chọn nhánh đích là `main`, viết mô tả, tạo.
4. Người khác review. Bạn sửa, commit, `git push`; PR tự cập nhật.
5. Được duyệt thì gộp trên GitHub, xóa nhánh.

## 2. Mô tả PR

Trả lời ba câu: **đổi gì**, **vì sao**, **kiểm tra thế nào**. Thay đổi giao diện thì kèm ảnh. Viết `Closes #12` thì khi gộp vào nhánh mặc định, issue số 12 tự đóng.

PR nhỏ được xem kỹ hơn và gộp nhanh hơn. Vài trăm dòng trở lên thì nên chia.

## 3. Review

Người review chọn một trong ba: **Comment** (nhận xét), **Approve** (đồng ý), **Request changes** (cần sửa).

- Người review: nói về code, không nói về người. Ghi rõ điều nào bắt buộc, điều nào là gợi ý.
- Người được review: trả lời từng nhận xét. Không đồng ý thì giải thích lý do. Sửa xong thì báo.

## 4. PR so sánh cái gì

PR hiện thay đổi của nhánh **từ lúc tách khỏi `main`**, bằng phép so ba chấm `main...nhánh`. Phép hai chấm `main..nhánh` so hai đầu nhánh, nên lẫn cả những gì `main` có thêm.

# Ví dụ

Mỗi ví dụ là một file `.sh` trong `code/`, dùng "máy chủ" giả lập như bài 011. Các bước bấm nút trên GitHub không có trong script.

## Ví dụ mẫu (I Do): từ nhánh tới PR, rồi sửa theo review

`demo.sh`: Minh thêm món sữa. Người review nhận xét giá sai.

```text
# minh
$ git switch -q -c add-milk
$ git push -q -u origin add-milk
$ git log --format=%s origin/main..add-milk
feat: add milk
$ git diff --stat origin/main...add-milk
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
# after review
$ git push -q
$ git log --format=%s origin/main..origin/add-milk
fix: correct milk price
feat: add milk
```

- Hai lệnh trước dòng `# after review` cho thấy đúng những gì người review sẽ thấy: một commit, một dòng thêm. Hãy tự xem trước khi mở PR.
- Sửa theo nhận xét là **commit thêm** rồi `git push`. Không mở PR mới.
- PR giờ có hai commit. Người review chỉ cần xem commit mới.

Mẫu mô tả cho PR này:

```
Thêm món sữa vào menu.

Vì sao: khách hỏi nhiều, đã có nhà cung cấp.
Kiểm tra: mở trang menu, thấy "sữa 28000" ở dòng cuối.

Closes #12
```

## Ví dụ mẫu, tiếp: `main` đã đi trước

`update.sh`: trong lúc PR chờ duyệt, Lan gộp việc khác vào `main`.

```text
# minh
# lan
# minh
$ git fetch -q
$ git log --format=%s add-milk..origin/main
docs: add address
$ git merge -q --no-edit origin/main
$ git push -q
$ git diff --stat origin/main...add-milk
 milk.txt | 1 +
 1 file changed, 1 insertion(+)
```

Gộp `origin/main` vào nhánh mình (chiều ngược với bài 009) để thử hai phần việc cùng nhau, và xử lý xung đột ở nhánh, không phải trên `main`. Dòng cuối cho thấy PR vẫn chỉ gồm việc của Minh. Nhóm nào thích lịch sử thẳng thì dùng rebase thay cho merge.

## Cùng làm (We Do): dọn dẹp sau khi gộp

PR đã được gộp trên GitHub và nhánh trên máy chủ đã bị xóa. Cập nhật máy mình.

```bash
git switch -q ____
git pull -q ____
git branch ____ add-milk
```

Gợi ý: cần một tùy chọn để quên những nhánh máy chủ không còn.

Đáp án: `main`, `--prune`, `-d`. Kết quả (`cleanup.sh`):

```text
# minh
# lan
# minh
$ git switch -q main
$ git pull -q --prune
$ git branch -d add-milk
Deleted branch add-milk (was 060ced6).
$ git branch -a
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```

Danh sách không còn `add-milk` ở cả hai nơi. `-d` cho xóa vì nhánh đã gộp. Nếu nhóm dùng nút **Squash and merge**, Git không nhận ra nhánh đã gộp và `-d` từ chối; khi đó kiểm tra lại PR đã gộp rồi mới dùng `-D`.

## Tự làm (You Do)

1. Đoán khác biệt giữa `git diff main add-milk` và `git diff main...add-milk` khi `main` có thêm `address.txt`. So với `two_dots.sh`:

```text
$ git diff --stat main add-milk
 address.txt | 1 -
 milk.txt    | 1 +
 2 files changed, 1 insertion(+), 1 deletion(-)
$ git diff --stat main...add-milk
 milk.txt | 1 +
 1 file changed, 1 insertion(+)
```

Dòng `address.txt | 1 -` ở phép đầu trông như Minh đã xóa file, thật ra chỉ là `main` có mà nhánh chưa có.

2. Tạo một repo trên GitHub, mở PR đầu tiên của bạn: sửa README trên một nhánh, viết mô tả đủ ba câu, tự gộp.
3. Tìm một PR trong dự án mã nguồn mở bạn dùng. Người review đã yêu cầu sửa gì, tác giả trả lời thế nào?

# Lỗi hay gặp

## 1. PR lẫn commit của việc khác

Tạo nhánh khi đang đứng ở một nhánh khác, nên PR kéo theo commit lạ. Cách sửa: luôn bắt đầu bằng `git switch main`, `git pull`, rồi mới `git switch -c`. Kiểm tra bằng `git log origin/main..HEAD`.

## 2. PR nghìn dòng

Người review lướt qua rồi bấm duyệt. Cách sửa: tách phần chuẩn bị (đổi tên, dời file) thành PR riêng, gộp trước.

## 3. Coi nhận xét là chê bai

Review là để bắt lỗi trước khi tới người dùng. Nhận xét khó hiểu thì hỏi lại; tranh luận dài trên PR thì gọi nhau nói chuyện, rồi ghi kết luận lại vào PR.

## 4. Đẩy thẳng lên `main`

Bỏ qua mọi bước trên. Nhóm nên bật bảo vệ nhánh để `main` chỉ nhận qua PR (L2).

# Tóm tắt

- Nhánh → push `-u` → PR → sửa bằng commit mới → gộp → dọn.
- Mô tả: đổi gì, vì sao, kiểm tra thế nào; `Closes #N`.
- Cập nhật nhánh từ `origin/main` khi `main` đi trước.
- `git pull --prune` và `git branch -d` sau khi gộp.

Bài tiếp theo: `014-project-team-workflow` — làm trọn quy trình với hai người.
