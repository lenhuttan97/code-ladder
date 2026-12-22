---
title: "Cài Git và commit đầu tiên"
track: git/core
level: L0
prereqs:
  - tracks/git/core/L0-beginner/001-why-version-control
status: verified
scene3d: null
sources:
  - https://git-scm.com/install/  # cách cài trên Windows, macOS, Linux
  - https://git-scm.com/docs/git-config  # user.name, user.email, init.defaultBranch
  - https://git-scm.com/docs/git-init  # nhánh đầu tiên hiện tên master, sẽ đổi thành main ở Git 3.0
  - https://git-scm.com/docs/git-add  # add chụp nội dung tại lúc chạy lệnh
  - https://git-scm.com/docs/git-status  # ý nghĩa hai cột của --short
  - https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository  # chỉ đọc để kiểm chứng (CC BY-NC-SA)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Cài Git và khai báo tên, email.
- Tạo repo bằng `git init` và đọc `git status`.
- Đưa file qua ba vùng bằng `git add` và `git commit`.
- Giải thích vì sao sửa file sau khi `add` thì phần sửa không vào commit.

# Giải thích

Bài 001 nói commit là một ảnh chụp có ghi chú. Bài này bạn tự chụp tấm đầu tiên. Mọi lệnh gõ trong **terminal**, ở thư mục của dự án.

## 1. Cài Git

| Máy | Cách cài |
|---|---|
| Windows | Tải bộ cài ở https://git-scm.com/install/windows, hoặc `winget install --id Git.Git -e --source winget`. Cài xong có thêm **Git Bash**, terminal dùng được mọi lệnh trong track này |
| macOS | `xcode-select --install`, hoặc `brew install git` nếu đã có Homebrew |
| Ubuntu, Debian | `sudo apt-get install git` |

Mở terminal **mới**, gõ `git --version`. Thấy dòng `git version 2.…` là xong. Track này cần bản 2.28 trở lên.

## 2. Khai báo tên và email

Commit nào cũng ghi người tạo, nên Git cần biết bạn là ai. Làm một lần cho mỗi máy, thay tên và email của bạn vào:

```text
$ git config --global user.name 'Lan Nguyen'
$ git config --global user.email lan@example.com
$ git config --global init.defaultBranch main
$ git config --global --list
user.name=Lan Nguyen
user.email=lan@example.com
init.defaultbranch=main
```

- `--global` nghĩa là áp dụng cho mọi repo trên máy này.
- `init.defaultBranch main` đặt tên cho nhánh đầu tiên là `main`, giống GitHub. Nhánh học ở bài 008; bây giờ chỉ cần biết đó là cái tên bạn sẽ thấy trong `git status`.
- Email này nằm trong commit, ai xem được repo là thấy. GitHub có email ẩn cho người không muốn lộ (Settings → Emails).

## 3. Ba vùng

Từ lúc sửa đến lúc lưu, một file đi qua ba nơi:

```text
thư mục làm việc  ──git add──▶  staging  ──git commit──▶  lịch sử (repo)
 (file bạn đang sửa)           (chọn để chụp)            (đã chụp)
```

Giống như chụp ảnh nhóm: ai cũng đang ở trong sân (thư mục làm việc), bạn gọi vài người vào khung hình (**staging**), rồi mới bấm máy (commit). Nhờ có bước gọi vào khung, bạn sửa năm file mà vẫn chụp riêng được hai file thuộc cùng một việc.

`git status` cho biết file nào đang ở đâu. Không chắc thì gõ nó; lệnh này không thay đổi gì cả.

# Ví dụ

Dòng bắt đầu bằng `$` là lệnh bạn gõ (không gõ dấu `$`). Dòng `# ghi menu.txt: …` nghĩa là dùng trình soạn thảo tạo hoặc sửa file, rồi lưu lại; dấu ` | ` là xuống dòng.

## Ví dụ mẫu (I Do): `demo.sh`

Tôi tạo thư mục `quan-nuoc`, vào trong đó rồi biến nó thành repo:

```text
$ git init
Initialized empty Git repository in /home/lan/quan-nuoc/.git/
```

Lịch sử sẽ nằm trong thư mục ẩn `.git`. Xóa `.git` là mất hết lịch sử, nên đừng đụng vào.

Tôi viết file đầu tiên rồi hỏi Git thấy gì:

```text
# ghi menu.txt: trà 30000
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	menu.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`Untracked` nghĩa là Git thấy file nhưng chưa theo dõi. Nó gợi ý luôn lệnh tiếp theo. Tôi đưa file vào khung hình:

```text
$ git add menu.txt
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   menu.txt
```

`git add` không in gì, vậy là thành công. File chuyển sang mục `Changes to be committed`, tức là đang ở staging. Giờ bấm máy:

```text
$ git commit -m 'Add tea to the menu'
[main (root-commit) db306c7] Add tea to the menu
 1 file changed, 1 insertion(+)
 create mode 100644 menu.txt
```

`-m` là ghi chú (message). `db306c7` là mã của commit; máy bạn sẽ ra mã khác, vì mã tính từ cả nội dung, tên người và giờ.

```text
$ git status
On branch main
nothing to commit, working tree clean
```

`working tree clean`: thư mục giống hệt ảnh chụp gần nhất, không còn gì chưa lưu.

## Cùng làm (We Do): commit riêng một file

Trong repo `quan-nuoc`, bạn vừa thêm dòng `cà phê 25000` vào `menu.txt`, vừa tạo `gio-mo-cua.txt` còn viết dở. Chỉ commit menu. Điền chỗ trống:

```text
$ git status --short
 M menu.txt
?? gio-mo-cua.txt
$ git ____ ____
$ git status --short
M  menu.txt
?? gio-mo-cua.txt
$ git ____ -m ____
```

`--short` in gọn, mỗi file một dòng, hai cột đầu là trạng thái: cột **trái** là staging, cột **phải** là thư mục làm việc. `M` là đã sửa (modified), `??` là chưa theo dõi.

Gợi ý: chữ `M` đổi từ cột phải sang cột trái. Lệnh nào làm việc đó?

Đáp án (`we_do.sh`):

```text
$ git add menu.txt
$ git status --short
M  menu.txt
?? gio-mo-cua.txt
$ git commit -m 'Add coffee to the menu'
[main 7d57f69] Add coffee to the menu
 1 file changed, 1 insertion(+)
$ git status --short
?? gio-mo-cua.txt
```

File viết dở vẫn nằm yên, chờ commit sau.

## Tự làm (You Do)

1. Tạo thư mục `nhat-ky`, chạy `git init`. Viết `ngay-1.txt` và `ngay-2.txt`, rồi tạo **hai** commit, mỗi commit một file. `git log --oneline` phải ra hai dòng như sau, commit mới ở trên (`you_do.sh`; mã của bạn sẽ khác):

```text
$ git log --oneline
e7652da Add day 2
2f3c3d1 Add day 1
$ git status --short
```

2. Sửa cả hai file rồi commit chung trong một lần. Bạn gõ `git add` thế nào?
3. Trước mỗi lệnh ở câu 2, đoán `git status --short` in gì rồi mới chạy để kiểm tra.

# Lỗi hay gặp

## 1. Commit mà quên `add`

```text
$ git commit -m 'Add opening hours'
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	gio-mo-cua.txt

nothing added to commit but untracked files present (use "git add" to track)
```

Vì sao: staging đang trống nên không có gì để chụp. Cách sửa: `git add gio-mo-cua.txt` rồi commit lại.

## 2. Sửa file sau khi đã `add`

```text
# ghi menu.txt: trà 30000
$ git add menu.txt
# ghi menu.txt: trà 35000
$ git commit -m 'Add tea to the menu'
[main (root-commit) d0edb8e] Add tea to the menu
 1 file changed, 1 insertion(+)
 create mode 100644 menu.txt
$ git status --short
 M menu.txt
$ git show HEAD:menu.txt
trà 30000
$ cat menu.txt
trà 35000
```

Không có thông báo lỗi, nhưng commit chứa giá cũ `30000`. Vì sao: `git add` chụp nội dung **đúng lúc bạn gõ lệnh**, phần sửa sau đó còn ở thư mục làm việc. Cách sửa: `git add menu.txt` lần nữa trước khi commit. Lỡ commit rồi thì commit tiếp phần còn lại.

## 3. Đứng sai thư mục

```text
$ git status
fatal: not a git repository (or any of the parent directories): .git
```

Vì sao: thư mục này và các thư mục chứa nó đều không có `.git`. Cách sửa: `cd` vào đúng thư mục dự án. Đừng gõ `git init` cho hết báo lỗi, vì làm vậy tạo thêm một repo ở chỗ sai.

## 4. Chưa khai báo tên và email

```text
$ git commit -m 'Add tea to the menu'
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: no email was given and auto-detection is disabled
```

Dòng `fatal` cuối cùng có thể khác trên máy bạn. Cách sửa: làm mục 2 ở trên, rồi commit lại; file vẫn còn trong staging.

# Tóm tắt

- Khai báo `user.name`, `user.email` một lần cho mỗi máy.
- `git init` tạo repo; `git status` cho biết file đang ở vùng nào.
- Thư mục làm việc → `git add` → staging → `git commit -m "…"` → lịch sử.
- `git add` chụp nội dung tại lúc gõ; sửa thêm thì `add` lại.

Bài tiếp theo: `003-history-and-diff` — xem lại các commit và biết ai đã đổi gì.
