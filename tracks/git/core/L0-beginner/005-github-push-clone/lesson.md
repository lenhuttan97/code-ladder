---
title: "Đưa code lên GitHub"
track: git/core
level: L0
prereqs:
  - tracks/git/core/L0-beginner/002-install-and-first-commit
status: verified
scene3d: null
sources:
  - https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent  # lệnh tạo khóa ecdsa -b 384 (xem 2026-12-22)
  - https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account
  - https://docs.github.com/en/authentication/connecting-to-github-with-ssh/testing-your-ssh-connection
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints
  - https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github  # tạo repo trống, không thêm README
  - https://git-scm.com/docs/git-push  # -u đặt nhánh theo dõi
  - https://git-scm.com/docs/git-clone
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Tạo khóa SSH, thêm khóa công khai vào GitHub và kiểm tra kết nối.
- Tạo repo trống trên GitHub và nối repo trên máy với nó.
- Đẩy commit bằng `git push`, đọc được "ahead of 'origin/main'".
- Tải một repo về máy khác bằng `git clone`.

# Giải thích

Từ bài 002, lịch sử chỉ nằm trên máy bạn. Hỏng ổ cứng là mất hết, và người khác không xem được. Bài này đặt một bản sao lên GitHub.

Bài dài hơn các bài trước vì có phần thiết lập. Phần đó chỉ làm **một lần cho mỗi máy**.

## 1. Remote: địa chỉ của bản sao

**Remote** là một repo ở nơi khác mà repo của bạn biết địa chỉ. Remote đầu tiên theo thói quen đặt tên là `origin`. Đó chỉ là tên gọi tắt cho một địa chỉ dài như `git@github.com:lan/quan-nuoc.git`.

- `git push`: gửi các commit của bạn **lên** remote.
- `git clone`: tải cả repo, gồm toàn bộ lịch sử, **về** một thư mục mới.

Git không tự đồng bộ. Commit xong mà chưa push thì GitHub chưa có gì mới.

## 2. Khóa SSH: để GitHub nhận ra máy bạn

**SSH** là cách kết nối an toàn giữa hai máy. Nó dùng một cặp khóa:

- **Khóa riêng** (`id_ecdsa`): ở lại máy bạn, không gửi cho ai, không đưa vào repo.
- **Khóa công khai** (`id_ecdsa.pub`): đưa cho GitHub.

Giống như bạn phát ổ khóa cho GitHub lắp vào cửa, còn chìa thì giữ trong túi. Ai thấy ổ khóa cũng không mở được cửa.

## 3. Thiết lập SSH, làm một lần

1. Tạo cặp khóa, thay email của bạn vào:

   ```bash
   ssh-keygen -t ecdsa -b 384 -C "lan@example.com"
   ```

   Được hỏi chỗ lưu file thì bấm Enter. Nếu nó hỏi `Overwrite`, bạn đã có khóa từ trước: gõ `n` và dùng khóa cũ. Được hỏi passphrase thì đặt một mật khẩu cho khóa; lúc gõ màn hình không hiện gì, đó là bình thường.
2. In khóa **công khai** ra rồi chép cả dòng:

   ```bash
   cat ~/.ssh/id_ecdsa.pub
   ```

3. Trên GitHub: ảnh đại diện → **Settings** → **SSH and GPG keys** → **New SSH key**. Đặt tên theo máy, ví dụ "Laptop của Lan", dán khóa vào, bấm **Add SSH key**.
4. Kiểm tra:

   ```bash
   ssh -T git@github.com
   ```

   Lần đầu máy hỏi có tin máy chủ này không. So dấu vân tay hiện ra với danh sách ở https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints, đúng thì gõ `yes`. Thành công khi thấy:

   ```text
   Hi lan! You've successfully authenticated, but GitHub does not provide shell access.
   ```

## 4. Tạo repo trên GitHub

Bấm **+** → **New repository**, đặt tên, chọn **Public** (ai cũng xem được) hoặc **Private** (chỉ người bạn mời). **Không** thêm README, `.gitignore` hay license ở bước này: repo trên máy đã có lịch sử, repo mới phải trống thì mới nhận được.

Trang tiếp theo hiện địa chỉ. Chọn thẻ **SSH**, địa chỉ bắt đầu bằng `git@github.com:`.

# Ví dụ

Để chạy được ở mọi máy, các file trong `code/` dùng một thư mục `../github.git` đóng vai GitHub. Trên thực tế, bạn thay nó bằng địa chỉ `git@github.com:…` của mình; các lệnh còn lại giống hệt.

## Ví dụ mẫu (I Do): `demo.sh`

Repo `quan-nuoc` của tôi có hai commit. Tôi nối nó với repo trống vừa tạo rồi kiểm tra địa chỉ:

```text
$ git remote add origin ../github.git
$ git remote -v
origin	../github.git (fetch)
origin	../github.git (push)
```

Một dòng để lấy về (fetch), một dòng để đẩy lên (push), thường giống nhau. Địa chỉ đúng rồi, tôi đẩy lên:

```text
$ git push -u origin main
To ../github.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

`-u` (viết tắt của `--set-upstream`) dặn Git nhớ rằng `main` trên máy đi với `main` trên `origin`. Nhờ đó các lần sau chỉ cần gõ `git push`.

Tôi sửa giá trà, commit, rồi hỏi trạng thái (`-q` là quiet, bảo Git in ít đi):

```text
# ghi menu.txt: trà 35000 | cà phê 25000
$ git add menu.txt
$ git commit -q -m 'Raise the tea price'
$ git status
On branch main
Your branch is ahead of 'origin/main' by 1 commit.

nothing to commit, working tree clean
```

`ahead of 'origin/main' by 1 commit`: máy tôi đi trước GitHub một commit. Thư mục sạch, nhưng GitHub chưa có gì mới. Tôi đẩy nốt:

```text
$ git push -q
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## Ví dụ mẫu, tiếp: lấy về máy khác

Ở máy mới, tôi không cần `git init`. `clone.sh`:

```text
$ git clone github.git may-moi
Cloning into 'may-moi'...
done.
$ cd may-moi
$ ls
menu.txt
$ git log --oneline
f9429c2 Add coffee to the menu
11b19db Add tea to the menu
$ git remote
origin
```

Có đủ file, đủ lịch sử, và `origin` đã được đặt sẵn. Địa chỉ để clone lấy ở nút **Code** trên trang repo.

## Cùng làm (We Do): đẩy commit thứ hai

Repo `nhat-ky` đã nối với `origin` và đẩy xong commit đầu bằng `-u`. Bạn vừa viết `ngay-2.txt`. Điền chỗ trống:

```text
$ git ____ ngay-2.txt
$ git ____ -q -m "Add day 2"
$ git log --oneline origin/main
1148965 Add day 1
$ git ____ -q
$ git log --oneline origin/main
____
```

Gợi ý: `origin/main` là những gì Git biết về `main` trên remote. Sau lệnh thứ hai, vì sao nó vẫn chỉ có một commit?

Đáp án (`we_do.sh`): commit chỉ ghi vào máy bạn, `push` mới gửi đi.

```text
$ git add ngay-2.txt
$ git commit -q -m 'Add day 2'
$ git log --oneline origin/main
1148965 Add day 1
$ git push -q
$ git log --oneline origin/main
8088d12 Add day 2
1148965 Add day 1
```

## Tự làm (You Do)

1. Làm mục 3 và 4 với tài khoản của bạn. Đạt khi `ssh -T git@github.com` chào đúng tên tài khoản.
2. Đẩy repo `nhat-ky` ở bài 002 lên GitHub, rồi tải lại trang để thấy file.
3. Clone chính repo đó vào một thư mục khác, tên `nhat-ky-ban-2`. Kiểm tra `git log --oneline` ở hai nơi giống nhau.
4. Sửa một file, commit, **chưa** push. Đoán `git status` nói gì, rồi chạy.

# Lỗi hay gặp

## 1. `Permission denied (publickey)`

GitHub không nhận ra khóa của máy này. Kiểm tra lần lượt: đã thêm khóa vào GitHub chưa; có dán đúng file `.pub` không; địa chỉ có bắt đầu bằng `git@github.com:` không. Rồi chạy lại `ssh -T git@github.com`.

## 2. Chưa có commit nào mà đã push

```text
$ git push -u origin main
error: src refspec main does not match any
error: failed to push some refs to '../github.git'
```

Vì sao: nhánh `main` chỉ có thật sau commit đầu tiên. Cách sửa: `git add`, `git commit`, rồi push. Lỗi này cũng hiện khi nhánh của bạn tên là `master`; xem tên ở dòng đầu của `git status`.

## 3. Quên nối remote

```text
$ git push -u origin main
fatal: 'origin' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

Vì sao: repo chưa biết `origin` là địa chỉ nào. Cách sửa: `git remote add origin <địa chỉ>`.

## 4. Nối nhầm địa chỉ

```text
$ git remote add origin git@github.com:lan/quan-nuoc.git
$ git remote add origin git@github.com:lan/quan-nuoc-moi.git
error: remote origin already exists.
$ git remote set-url origin git@github.com:lan/quan-nuoc-moi.git
$ git remote -v
origin	git@github.com:lan/quan-nuoc-moi.git (fetch)
origin	git@github.com:lan/quan-nuoc-moi.git (push)
```

`add` chỉ dùng cho tên mới. Muốn đổi địa chỉ của `origin` thì dùng `set-url`.

## 5. Dán nhầm khóa riêng

File không có đuôi `.pub` là khóa riêng. Lỡ gửi nó cho ai hoặc đưa lên mạng thì coi như đã lộ: xóa khóa tương ứng trong GitHub, rồi tạo cặp mới.

# Tóm tắt

- Remote là repo ở nơi khác; `origin` là tên gọi của địa chỉ đó.
- Khóa công khai (`.pub`) đưa cho GitHub, khóa riêng giữ trên máy.
- Lần đầu: tạo repo trống, `git remote add origin …`, `git push -u origin main`. Các lần sau: `git push`.
- Commit nằm trên máy cho tới khi bạn push.
- `git clone <địa chỉ>` tải cả file lẫn lịch sử.

Bài tiếp theo: `006-project-first-repo` — đưa một bài tập thật lên GitHub.
