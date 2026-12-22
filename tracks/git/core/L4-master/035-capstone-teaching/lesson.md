---
title: ""Capstone: viết Git thu nhỏ và dạy lại rebase""
track: git/core
level: L4
prereqs:
  - tracks/git/core/L4-master/031-object-model
  - tracks/git/core/L4-master/032-refs-and-head
  - tracks/git/core/L4-master/033-merge-internals
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Internals-Git-Objects  # object format check
  - https://git-scm.com/docs/git-rebase  # content check for the rebase demo
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Viết một chương trình tạo commit mà Git thật đọc được.
2. Dùng Git thật làm trọng tài để kiểm tra chương trình của mình.
3. Giải thích rebase cho người mới bằng một ví dụ chạy được.
4. Nhận ra chỗ mình chưa hiểu qua câu hỏi của người nghe.

# Giải thích

Bài 031 đến 033 mở từng phần của Git. Bài này ghép lại theo hai hướng: tự dựng, và tự giảng. Cả hai đều không cho phép bạn nói lướt.

## Vì sao tự dựng lại?

Đọc "tree là danh sách tên và mã" thì thấy dễ. Khi viết, bạn phải biết mã nằm ở dạng 20 byte hay 40 ký tự, các mục sắp thế nào, dòng đầu có gì. Git thật có lệnh `fsck` để nói bạn đúng hay sai.

## Phạm vi nhỏ có chủ ý

Bản thu nhỏ có ba lệnh: `init`, `commit`, `log`. Không có index (commit chụp cả thư mục), không nhánh thứ hai, không pack, không giữ quyền thực thi của file. Nói rõ phần bỏ qua cũng là một phần của việc giải thích.

# Ví dụ

## Ví dụ mẫu (I Do): Git trong khoảng 90 dòng

```python
"""A tiny Git: init, commit, log. Real Git can read what it writes."""
import hashlib
import sys
import time
import zlib
from pathlib import Path


class MiniGit:
    def __init__(self, folder, clock=time.time):
        self.folder, self.git = Path(folder), Path(folder) / ".git"
        self.clock = clock

    def init(self):
        for name in ("objects", "refs/heads"):
            (self.git / name).mkdir(parents=True)
        (self.git / "HEAD").write_text("ref: refs/heads/main\n")

    def commit(self, message, author="Lan <lan@example.com>"):
        lines = [f"tree {self._write_tree(self.folder)}"]
        parent = self._read_branch()
        if parent:
            lines.append(f"parent {parent}")
        when = f"{int(self.clock())} +0000"
        lines += [f"author {author} {when}", f"committer {author} {when}", "", message, ""]
        new = self._write("commit", "\n".join(lines).encode())
        self._branch_file().write_text(new + "\n")
        return new

    def log(self):
        current = self._read_branch()
        while current:
            header, _, message = self._read(current).partition(b"\n\n")
            yield current, message.decode().strip()
            parents = [line[7:] for line in header.decode().splitlines() if line.startswith("parent ")]
            current = parents[0] if parents else None

    def _write(self, kind, content):
        data = f"{kind} {len(content)}\0".encode() + content
        name = hashlib.sha1(data).hexdigest()
        path = self.git / "objects" / name[:2] / name[2:]
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(zlib.compress(data))
        return name

    def _read(self, name):
        data = zlib.decompress((self.git / "objects" / name[:2] / name[2:]).read_bytes())
        return data.partition(b"\0")[2]

    def _write_tree(self, folder):
        entries = []
        for path in folder.iterdir():
            if path.name == ".git":
                continue
            if path.is_dir():
                entries.append((path.name + "/", b"40000", path.name, self._write_tree(path)))
            else:
                entries.append((path.name, b"100644", path.name, self._write("blob", path.read_bytes())))
        content = b"".join(
            mode + b" " + name.encode() + b"\0" + bytes.fromhex(object_id)
            for _, mode, name, object_id in sorted(entries))
        return self._write("tree", content)

    def _branch_file(self):
        return self.git / (self.git / "HEAD").read_text().removeprefix("ref: ").strip()

    def _read_branch(self):
        path = self._branch_file()
        return path.read_text().strip() if path.exists() else None


def main(arguments):
    repo = MiniGit(".")
    match arguments:
        case ["init"]:
            repo.init()
        case ["commit", message]:
            print(repo.commit(message))
        case ["log"]:
            for name, message in repo.log():
                print(name[:7], message)
        case _:
            sys.exit("usage: mini_git.py init | commit <message> | log")


if __name__ == "__main__":
    main(sys.argv[1:])
```

Những quyết định đáng chú ý:

1. `_write` băm loại, độ dài và nội dung, rồi nén và ghi. Đã có file thì thôi, vì cùng tên nghĩa là cùng nội dung.
2. `_write_tree` gọi chính nó cho thư mục con trước. Phải có mã của con thì mới viết được tree cha.
3. Trong tree, mã nằm ở dạng 20 byte (`bytes.fromhex`). Thư mục được sắp như thể tên có dấu `/` ở cuối, một chi tiết chỉ lộ ra khi so với Git thật.
4. `commit` chỉ dời nhánh ở bước cuối. Hỏng giữa chừng thì thừa vài đối tượng, lịch sử cũ không sao.
5. `log` lần theo dòng `parent`.

Cho Git thật đọc kết quả:

`demo.sh`:

```bash
mini="$PWD/mini_git.py"
source ./lib.sh
mkdir shop && cd shop
python3 "$mini" init
printf 'tea\n' > menu.txt
python3 "$mini" commit "add menu" > /dev/null
mkdir docs && printf '8-17\n' > docs/hours.txt
python3 "$mini" commit "add hours" > /dev/null

echo "mini git:"
python3 "$mini" log | cut -d' ' -f2-
echo "real git:"
git log --format=%s --stat
git fsck && echo "fsck finds no problem"
```

```
mini git:
add hours
add menu
real git:
add hours

 docs/hours.txt | 1 +
 1 file changed, 1 insertion(+)
add menu

 menu.txt | 1 +
 1 file changed, 1 insertion(+)
fsck finds no problem
```

`fsck` không báo lỗi. Trong `test_mini_git.py`, mã tree còn được so với `git write-tree`, kể cả trường hợp có cả `a.txt` lẫn thư mục `a`.

## Cùng làm (We Do): giảng rebase trong năm phút

`rebase_demo.sh`:

```bash
source ./lib.sh
new_repo shop
save "base" menu.txt 'tea'
git switch -q -c feature
save "add map" map.txt 'map'
git switch -q main
save "add hours" hours.txt '8-17'
git switch -q feature
old=$(git rev-parse HEAD)
echo "before: $(git log --format=%s | paste -sd, -)"
tick; git rebase -q main
echo "after:  $(git log --format=%s | paste -sd, -)"
echo "same commit id: $([[ $old == $(git rev-parse HEAD) ]] && echo yes || echo no)"
echo "same change: $([[ $(git show "$old" | git patch-id | cut -c1-40) == $(git show HEAD | git patch-id | cut -c1-40) ]] && echo yes || echo no)"
echo "old commit still there: $(git log -1 --format=%s "$old")"
```

```
before: add map,base
after:  add map,add hours,base
same commit id: no
same change: yes
old commit still there: add map
```

Hoàn thành lời giảng:

```
Câu hỏi:     Vì sao sau rebase, push lại bị từ chối?
Tình huống:  Bạn làm nhánh feature. Trong lúc đó main có thêm commit.
Dự đoán:     Sau rebase, commit "add map" có còn là commit cũ không?
Con số:      ____
Giải thích:  ____   (gợi ý: commit chứa mã của cha)
Hiểu lầm:    ____
Kiểm tra:    ____
```

Đáp án tham khảo:

- **Con số**: cùng thay đổi (`same change: yes`), khác mã (`same commit id: no`).
- **Giải thích**: rebase chép từng commit lên gốc mới. Cha đổi nên mã đổi. Remote đang giữ bản cũ, và nhánh của bạn không còn chứa bản đó nên Git không cho đè.
- **Hiểu lầm**: "rebase dời commit". Bản cũ vẫn còn, tìm được bằng reflog. Vì vậy rebase nhánh người khác đang dùng thì họ sẽ có cả hai bản.
- **Kiểm tra**: "main không có commit mới, bạn rebase thì mã có đổi không?" Không, vì cha không đổi nên Git để nguyên.

## Tự làm (You Do)

Chọn một hướng:

1. **Dựng tiếp**: thêm lệnh `branch <tên>` và `switch <tên>` cho `mini_git.py`. `switch` chỉ cần đổi HEAD ở bước đầu. Sau đó ghi lại file từ tree. So với Git thật bằng `git status`.
2. **Dựng merge**: dùng `merge_files` của bài 033 để ghép hai nhánh, commit có hai dòng `parent`.
3. **Giảng**: chọn một câu hỏi của track (vì sao xóa nhánh không mất commit, vì sao merge cần ba bản) và giảng cho một người chưa biết. Ghi lại câu họ hỏi mà bạn không trả lời được ngay.

Tiêu chí tự chấm:

- Git thật chấp nhận kết quả (`git fsck`), hoặc ví dụ chạy hai lần ra cùng kết quả.
- Người nghe được dự đoán trước khi thấy kết quả.
- Phần bị bỏ qua được nói rõ.
- Câu hỏi cuối là một tình huống mới, không phải nhắc lại lời giảng.

# Lỗi hay gặp

## 1. Ghi mã trong tree bằng 40 ký tự

Chương trình của bạn tự đọc lại được nên tưởng đúng. Git thật thì báo tree hỏng. Sửa: kiểm tra với công cụ gốc, không chỉ với code đọc do mình viết. Một hiểu lầm nằm ở cả hàm ghi lẫn hàm đọc sẽ tự che nhau.

## 2. Dời nhánh trước khi ghi xong đối tượng

Mất điện giữa chừng thì nhánh trỏ tới commit không tồn tại. Sửa: ghi blob, tree, commit, rồi mới ghi ref. Git thật cũng theo thứ tự này. Đây cùng ý với nhật ký ghi trước ở `database/core` bài 034.

## 3. Giảng rebase bằng câu lệnh

"Gõ `git rebase main`, rồi `git push --force-with-lease`." Người nghe làm được đúng một lần, và hoảng khi kết quả khác đi. Sửa: giảng cái gì được tạo ra và cái gì còn lại, câu lệnh đến sau.

## 4. Nói "rebase nguy hiểm, đừng dùng"

Nói quá thì dễ nhớ và sai. Sửa: nói phạm vi. Nhánh chỉ mình bạn dùng thì rebase thoải mái; nhánh người khác đang dựa vào thì đừng.

# Tóm tắt

- Git là kho đối tượng cộng với vài con trỏ; 90 dòng Python đủ để tạo commit thật.
- Lấy công cụ gốc làm trọng tài cho bản tự viết.
- Ghi dữ liệu trước, dời con trỏ sau.
- Rebase tạo commit mới có cùng thay đổi; commit cũ vẫn còn.

Đây là bài cuối của `git/core`.
