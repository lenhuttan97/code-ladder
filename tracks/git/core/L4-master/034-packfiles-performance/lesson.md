---
title: ""Packfile: 51 ảnh chụp nhỏ hơn một file gốc""
track: git/core
level: L4
prereqs:
  - tracks/git/core/L3-senior/029-large-repos
  - tracks/git/core/L4-master/031-object-model
status: verified
scene3d: null
sources:
  - https://git-scm.com/book/en/v2/Git-Internals-Packfiles
  - https://git-scm.com/docs/git-maintenance
  - https://git-scm.com/docs/git-pack-objects  # delta window and depth
  - https://git-scm.com/docs/git-clone  # --depth, --filter
  - https://git-scm.com/docs/git-gc
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Phân biệt đối tượng rời và packfile, đo cả hai bằng `count-objects`.
2. Giải thích delta và vì sao bản mới nhất thường được lưu nguyên.
3. Tìm file lớn nhất trong lịch sử của một repo.
4. Chọn đúng cách chữa cho repo chậm: `maintenance`, clone nông, clone một phần, hay viết lại lịch sử.

# Giải thích

Bài 031 nói mỗi commit chụp toàn bộ, mỗi phiên bản của file là một blob riêng. File 110 KB sửa 50 lần sẽ thành 51 blob. Vậy mà repo thật không phình tới mức đó.

## Đối tượng rời

Đối tượng mới được ghi thành từng file nén riêng, gọi là **đối tượng rời** (loose object). Ghi thì nhanh. Nhưng hai phiên bản gần giống nhau vẫn chiếm chỗ hai lần, và hàng chục nghìn file nhỏ làm hệ thống file chậm đi.

## Packfile và delta

`git gc` gom chúng vào một **packfile**. Trong đó, các đối tượng giống nhau được lưu dưới dạng **delta**: "lấy đối tượng kia, chép đoạn này, thêm đoạn này". Kèm theo là file `.idx` để tìm nhanh vị trí của từng mã.

Git chọn các cặp gần giống nhau dựa trên tên file và kích thước, không dựa trên thứ tự commit. Bản mới thường được lưu nguyên, bản cũ lưu bằng delta, vì bản mới hay được đọc hơn.

`fetch` và `push` cũng gửi packfile, nên mạng cũng được lợi.

# Ví dụ

`lib_big.sh` tạo repo có `stock.txt` 5000 dòng, sửa 50 lần, mỗi lần một dòng.

## Ví dụ mẫu (I Do): trước và sau `gc`

`pack.sh`:

```bash
source ./lib_big.sh
disk() {
    git cat-file --batch-all-objects --batch-check='%(objecttype) %(objectsize:disk)' |
        awk '$1 == "blob" { sum += $2 } END { print int(sum / 1024) }'
}
echo "one version: $(($(wc -c < stock.txt) / 1024)) KB, 51 versions: $(($(wc -c < stock.txt) * 51 / 1024)) KB"
loose=$(disk)
echo "loose objects: $(kb count), blobs compressed one by one: more than $((loose / 100 * 100)) KB"
git gc -q
packed=$(disk)
echo "after gc: loose $(kb count), in pack $(kb in-pack), all blobs smaller than one plain version: $( ((packed < 110)) && echo yes || echo no)"
```

```
one version: 110 KB, 51 versions: 5658 KB
loose objects: 153, blobs compressed one by one: more than 1800 KB
after gc: loose 0, in pack 153, all blobs smaller than one plain version: yes
```

1. Chép tay 51 phiên bản cần hơn 5 MB.
2. Đối tượng rời đã nén từng cái, còn gần 2 MB. Có 153 đối tượng vì mỗi commit thêm một blob, một tree, một commit.
3. Trong pack, cả 51 phiên bản nhỏ hơn **một** bản gốc chưa nén.

Git tự chạy việc này khi có nhiều đối tượng rời, nên bạn ít khi phải gọi `gc`.

## Bản nào được lưu nguyên?

`delta.sh`:

```bash
source ./lib_big.sh
git gc -q
echo "size of the file and what the pack stores for it:"
for commit in HEAD HEAD~1 HEAD~50; do
    printf '%-8s ' "$commit"
    git rev-parse "$commit:stock.txt" | git cat-file --batch-check='%(objectsize) bytes, stored %(objectsize:disk)' |
        awk '{ print $1, $2, ($4 > 10000 ? "stored whole" : "stored as a small delta") }'
done
```

```
size of the file and what the pack stores for it:
HEAD     113606 bytes, stored whole
HEAD~1   113601 bytes, stored as a small delta
HEAD~50  113356 bytes, stored as a small delta
```

Kích thước thật của ba phiên bản gần như nhau, nhưng chỉ bản mới nhất được lưu nguyên. Bản cũ nhất phải đi qua một chuỗi delta để dựng lại. Git giới hạn chuỗi này (mặc định 50 bước) để việc đọc không quá chậm.

## Khi clone quá nặng

`shallow.sh` so ba kiểu clone:

```bash
source ./lib_big.sh
cd ..
git clone -q "file://$PWD/shop" full
git clone -q --depth 1 "file://$PWD/shop" shallow
git -C shop config uploadpack.allowFilter true
git clone -q --filter=blob:none "file://$PWD/shop" partial
for copy in full shallow partial; do
    blobs=$(git -C "$copy" cat-file --batch-all-objects --batch-check="%(objecttype)" --unordered 2> /dev/null | grep -c blob)
    echo "$copy: $(git -C "$copy" rev-list --count HEAD) commits, $blobs file versions stored"
done
```

```
full: 51 commits, 51 file versions stored
shallow: 1 commits, 1 file versions stored
partial: 51 commits, 1 file versions stored
```

- **Nông** (`--depth 1`): chỉ một commit. Hợp với CI chạy một lần rồi bỏ. `log`, `blame` và merge base thiếu dữ liệu.
- **Một phần** (`--filter=blob:none`): đủ lịch sử commit, nội dung cũ tải khi cần. Hợp với máy của lập trình viên trên repo lớn. Lúc mất mạng, xem nội dung cũ có thể lỗi.

## Cùng làm (We Do): repo này nặng vì đâu?

Chạy `git count-objects -vH` và đọc:

```
count: 48210
size: 1.20 GiB
in-pack: 90331
packs: 61
size-pack: 310.00 MiB
```

1. Bao nhiêu đối tượng chưa được gom? Dấu hiệu gì?
2. Có 61 pack thì tìm một đối tượng phải làm gì?
3. Nên chạy lệnh nào? Dự đoán `count` và `packs` sau đó.

Đáp án: (1) 48 210 đối tượng rời chiếm 1,2 GB, việc dọn tự động đã không chạy. (2) Có thể phải tra lần lượt nhiều file `.idx`. (3) `git gc`; sau đó còn 1 pack và rất ít đối tượng rời. Các đối tượng không ai trỏ tới còn được giữ một thời gian (mặc định hai tuần).

Muốn việc này chạy định kỳ ở nền thì dùng `git maintenance start`. Lệnh đó còn ghi **commit-graph**, một file tóm tắt quan hệ cha con giúp `log --graph` và `merge-base` nhanh hơn (`maintenance.sh`):

```
$ git commit-graph write --reachable
$ ls .git/objects/info
commit-graph
$ git config set maintenance.auto false
$ git maintenance run --task=gc --quiet
loose left: 0
```

## Tự làm (You Do)

1. Trong repo lớn nhất bạn có, tìm 10 blob lớn nhất trong lịch sử bằng lệnh ở phần Lỗi hay gặp số 1.
2. So `git clone` đủ và `git clone --filter=blob:none` trên cùng một repo công khai: thời gian và dung lượng `.git`.
3. Với từng trường hợp, chọn một cách chữa: (a) CI mất 4 phút để clone; (b) `git status` chậm trên thư mục 300 000 file; (c) lịch sử có file video 2 GB đã xóa từ lâu.

Gợi ý bài 3: (a) clone nông. (b) Nghẽn ở việc quét file, không phải ở pack: bật `core.fsmonitor` và `core.untrackedCache`, hoặc dùng sparse checkout (bài 029). (c) Viết lại lịch sử bằng `git filter-repo`, sau khi cả nhóm đồng ý, vì mọi mã commit sau đó đều đổi.

# Lỗi hay gặp

## 1. Xóa file lớn rồi chờ repo nhỏ lại

`misconception_delete.sh`:

```bash
source ./lib.sh
new_repo shop
save "code" app.py 'print("hi")'
head -c 3000000 /dev/zero | openssl enc -aes-128-ctr -K 00000000000000000000000000000000 -iv 00000000000000000000000000000000 > video.bin
save "add video"
git rm -q video.bin
save "remove video"
git gc -q
echo "working files: $(du -cb app.py | tail -1 | cut -f1) bytes"
echo "history over 2 MB: $(($(git count-objects -v | awk '/size-pack/ { print $2 }') > 2000))"
echo "biggest objects:"
git rev-list --objects --all |
    git cat-file --batch-check='%(objectsize) %(objecttype) %(rest)' | sort -rn | head -2
```

```
working files: 12 bytes
history over 2 MB: 1
biggest objects:
3000000 blob video.bin
203 commit
```

Vì sao: commit cũ vẫn trỏ tới blob 3 MB, nên `gc` không được phép xóa. Mọi người clone vẫn tải nó. Sửa: chặn trước khi commit bằng hook hoặc Git LFS; đã lỡ rồi thì viết lại lịch sử.

## 2. Chạy `git gc --aggressive` mỗi khi thấy chậm

`--aggressive` tính lại toàn bộ delta, tốn CPU rất lâu và thường chỉ nhỏ hơn chút ít. Nó không giúp gì cho `git status`. Sửa: đo xem lệnh nào chậm (`GIT_TRACE2_PERF=1 git status`), rồi chữa đúng chỗ.

## 3. Lưu file nhị phân thay đổi hằng ngày

Ảnh, video, file nén đã được nén sẵn. Đổi một chút là phần lớn byte khác đi, nên delta gần như vô dụng, và mỗi phiên bản cộng đủ kích thước vào repo. Sửa: Git LFS hoặc kho lưu trữ riêng.

## 4. Dùng `--depth 1` cho việc cần lịch sử

`git describe`, `git blame` hoặc so với `main` trong CI cho kết quả sai hay báo lỗi. Sửa: tăng độ sâu, chạy `git fetch --unshallow`, hoặc dùng clone một phần.

# Tóm tắt

- Đối tượng mới nằm rời; `gc` gom vào packfile và lưu chênh lệch.
- Delta là cách nén, mô hình vẫn là ảnh chụp đầy đủ.
- Còn commit trỏ tới thì đối tượng còn, dù file đã bị xóa.
- Clone nông bỏ lịch sử; clone một phần giữ lịch sử, tải nội dung khi cần.
- Đo trước, chữa sau: chậm vì clone, vì pack hay vì số file là ba bệnh khác nhau.

Bài tiếp theo: `035-capstone-teaching`, viết một bản Git thu nhỏ rồi dùng nó để dạy.
