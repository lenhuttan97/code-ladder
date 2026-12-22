---
title: ""Blob, tree, commit: tự tạo một commit không dùng git commit""
track: git/core
level: L4
prereqs:
  - tracks/git/core/L2-mid/019-reset-and-reflog
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Internals-Git-Objects
  - https://git-scm.com/docs/git-hash-object
  - https://git-scm.com/docs/git-commit-tree
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mở thư mục `.git/objects` và đọc nội dung một đối tượng.
2. Phân biệt blob, tree, commit và nói cái nào giữ tên file.
3. Tạo một commit bằng lệnh cấp thấp.
4. Giải thích vì sao sửa một commit cũ làm đổi mã của mọi commit sau nó.

# Giải thích

Bài 019 cứu commit đã mất bằng `reflog`. Vì sao cứu được? Vì Git gần như chỉ thêm, hiếm khi xóa. Để thấy điều đó, ta mở kho của Git ra xem.

## Git là một kho tra theo nội dung

Mọi thứ Git lưu là **đối tượng** (object). Tên của đối tượng là mã băm của chính nội dung nó. Cùng nội dung thì cùng tên, nên không bao giờ lưu hai lần. Đổi một byte thì ra tên khác.

## Ba loại đối tượng chính

- **Blob**: nội dung một file. Không có tên file, không có đường dẫn.
- **Tree**: một thư mục. Mỗi dòng gồm quyền, loại, mã và **tên**.
- **Commit**: trỏ tới một tree, tới commit cha, kèm tác giả, thời gian, thông điệp.

(Loại thứ tư là tag có chú thích, sẽ gặp ở bài 032.)

Commit trỏ tới ảnh chụp **toàn bộ** thư mục, không phải danh sách thay đổi. `git diff` tính ra thay đổi bằng cách so hai ảnh chụp.

# Ví dụ

Các script trong `code/` chạy trong một repo tạm. `lib.sh` đặt sẵn tác giả và thời gian để mã băm không đổi giữa các lần chạy.

## Ví dụ mẫu (I Do): từ nội dung tới commit

Trước hết, lưu một blob (`blob.sh`):

```
$ git hash-object -w menu.txt
a01ebc374d00a6e64f55100ae31cf6aef8858f10
$ find .git/objects -type f
.git/objects/a0/1ebc374d00a6e64f55100ae31cf6aef8858f10
$ git cat-file -t a01ebc3
blob
$ git cat-file -p a01ebc3
tea
```

Hai ký tự đầu của mã là tên thư mục, 38 ký tự còn lại là tên file. File được nén bằng zlib nên phải đọc qua `cat-file`.

Giờ tạo trọn một commit (`by_hand.sh`):

```bash
source ./lib.sh
new_repo shop
printf 'tea\n' > menu.txt

blob=$(git hash-object -w menu.txt)
git update-index --add --cacheinfo 100644 "$blob" menu.txt
tree=$(git write-tree)
echo "tree   $tree"
git cat-file -p "$tree"

tick
commit=$(echo "add menu" | git commit-tree "$tree")
echo "commit $commit"
git cat-file -p "$commit"

git update-ref refs/heads/main "$commit"
run git log --oneline --stat
```

```
tree   1ccbbdef05fa58a12519912ebe39307d989eafae
100644 blob a01ebc374d00a6e64f55100ae31cf6aef8858f10	menu.txt
commit ac28e95f3246ee547b32b7c66da01fc414a9a953
tree 1ccbbdef05fa58a12519912ebe39307d989eafae
author Lan <lan@example.com> 1772350060 +0700
committer Lan <lan@example.com> 1772350060 +0700

add menu
$ git log --oneline --stat
ac28e95 add menu
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
```

Từng bước và lý do:

1. `hash-object -w` lưu nội dung. Chưa ai biết nó tên `menu.txt`.
2. `update-index` ghi vào index: "mã này nằm ở đường dẫn `menu.txt`". `git add` làm hai bước này cùng lúc.
3. `write-tree` biến index thành tree. Tên file xuất hiện ở đây.
4. `commit-tree` tạo commit trỏ tới tree. Chưa nhánh nào biết commit này.
5. `update-ref` cho `main` trỏ tới nó. Giờ `git log` mới thấy.

`git commit` gộp bước 3, 4 và 5.

## Mã băm được tính thế nào?

Git băm thêm một dòng đầu gồm loại và độ dài (`sha.py`):

```python
import hashlib


def object_id(kind, content):
    return hashlib.sha1(f"{kind} {len(content)}\0".encode() + content).hexdigest()


if __name__ == "__main__":
    print("git id:  ", object_id("blob", b"tea\n"))
    print("raw sha1:", hashlib.sha1(b"tea\n").hexdigest())
```

```
git id:   a01ebc374d00a6e64f55100ae31cf6aef8858f10
raw sha1: 9034c16d1fc84dbd44d006e5c7381782ceb51de7
```

Dòng đầu khớp với mã blob ở trên. Repo mặc định dùng SHA-1; Git cũng hỗ trợ SHA-256 qua `git init --object-format=sha256`.

## Commit thứ hai tốn bao nhiêu chỗ?

`reuse.sh` sửa một file, giữ nguyên thư mục `docs`:

```
== HEAD~1
040000 tree fd6f57396782453e6a1898946e5d09cb3c2512ec	docs
100644 blob a01ebc374d00a6e64f55100ae31cf6aef8858f10	menu.txt
== HEAD
040000 tree fd6f57396782453e6a1898946e5d09cb3c2512ec	docs
100644 blob 4ce641169867e78270c67991d5463b760c3dfe8d	menu.txt
objects: 8
      3 blob
      2 commit
      3 tree
```

Mã của `docs` không đổi, nên commit thứ hai trỏ lại tree cũ. Chỉ có một blob, một tree gốc và một commit là mới. "Chụp toàn bộ" nghe tốn kém nhưng phần không đổi được dùng lại.

## Cùng làm (We Do): lần theo dây chuyền

Commit C1 rồi C2 (cha là C1). Bạn sửa thông điệp của C1. Điền "đổi" hoặc "giữ nguyên":

```
Mã blob của các file:   ____
Mã tree của C1:         ____
Mã của C1:              ____   vì ____
Mã của C2:              ____   vì ____
```

Đáp án: blob và tree giữ nguyên, vì nội dung file không đổi. Mã C1 đổi, vì thông điệp nằm trong commit. Mã C2 đổi, vì nội dung của nó có dòng `parent` chứa mã C1. Cứ thế tới commit cuối. Đây là lý do rebase viết lại cả chuỗi commit phía sau.

## Tự làm (You Do)

1. Tạo `a.txt` và `b.txt` cùng nội dung rồi `git add`. Có bao nhiêu blob?
2. Tạo commit thứ hai bằng tay, có `-p` trỏ tới commit đầu.
3. Trong một repo thật của bạn, bắt đầu từ `git cat-file -p HEAD`, lần xuống tới nội dung của một file nằm trong thư mục con.

Lời giải bài 1 và 2 (`you_do.sh`):

```bash
source ./lib.sh
new_repo shop

echo "1. two files, same content:"
printf 'tea\n' > a.txt
printf 'tea\n' > b.txt
git add .
git cat-file --batch-all-objects --batch-check

echo "2. a commit with a parent, made by hand:"
save "first"
printf 'milk\n' > c.txt
git add c.txt
tick
child=$(git commit-tree "$(git write-tree)" -p HEAD -m "second")
git update-ref refs/heads/main "$child"
git log --format='%h %s'
```

```
1. two files, same content:
a01ebc374d00a6e64f55100ae31cf6aef8858f10 blob 4
2. a commit with a parent, made by hand:
9d12dba second
cb83f3c first
```

Bài 1: chỉ một blob. Hai tên file nằm trong tree và cùng trỏ tới nó.

# Lỗi hay gặp

## 1. "Git lưu việc đổi tên file"

`misconception_rename.sh`:

```
$ git ls-tree HEAD~1
100644 blob 6b9ac1dcb5696d3603b2c312ef6ab830ef9aa47c	menu.txt
$ git ls-tree HEAD
100644 blob 6b9ac1dcb5696d3603b2c312ef6ab830ef9aa47c	drinks.txt
$ git show --stat --format=%s HEAD
rename menu

 menu.txt => drinks.txt | 0
 1 file changed, 0 insertions(+), 0 deletions(-)
```

Vì sao: hai tree có cùng mã blob, chỉ khác tên. Không chỗ nào ghi "đổi tên". Dòng `menu.txt => drinks.txt` do lệnh hiển thị **đoán** ra khi thấy nội dung giống nhau. Vì vậy đổi tên kèm sửa nhiều trong cùng commit có thể khiến Git không nhận ra. Sửa: đổi tên trong một commit riêng.

## 2. "`--amend` sửa commit tại chỗ"

`misconception_amend.sh`:

```
before ac28e95f3246ee547b32b7c66da01fc414a9a953
after  21aee284d16a1f7fa215288a3f9861c82815c9d1
same tree: yes
old commit still readable: add menu
```

Vì sao: đối tượng không sửa được, vì tên gắn với nội dung. Git tạo commit mới và dời nhánh sang. Commit cũ vẫn đọc được bằng mã. Nếu đã push commit cũ, người khác vẫn đang giữ nó.

## 3. "Commit lưu diff"

Commit trỏ tới ảnh chụp đầy đủ. Vì vậy `git checkout` một commit cũ không phải áp dụng lại hàng nghìn bản vá. Bài 034 nói về pack, nơi Git có lưu phần chênh lệch để tiết kiệm chỗ; đó là cách nén, không phải mô hình dữ liệu.

## 4. "Xóa file rồi commit là bí mật đã biến mất"

Blob chứa bí mật vẫn nằm trong kho và mọi bản clone. Bài 028 nói cách xử lý: thu hồi khóa trước.

# Tóm tắt

- Tên đối tượng là mã băm của loại, độ dài và nội dung.
- Blob giữ nội dung, tree giữ tên và cấu trúc, commit giữ ảnh chụp và lịch sử.
- Đối tượng không bao giờ bị sửa; "sửa" nghĩa là tạo cái mới.
- Mã của commit phụ thuộc vào cha, nên sửa một commit làm đổi mọi commit sau.

Bài tiếp theo: `032-refs-and-head`, thứ duy nhất thật sự di chuyển trong Git.
