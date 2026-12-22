---
title: "Repo lớn: submodule, sparse checkout, partial clone, LFS"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L1-junior/011-fetch-and-pull
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-submodule
  - https://git-scm.com/docs/git-sparse-checkout
  - https://git-scm.com/docs/partial-clone
  - https://git-scm.com/docs/git-clone
  - https://git-lfs.com/
  - https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tìm ra thứ làm repo phình to.
2. Chọn giữa submodule, sparse checkout, partial clone và Git LFS theo vấn đề đang gặp.
3. Lấy một phần của monorepo về máy.
4. Giải thích vì sao xóa file lớn không làm repo nhỏ lại.

# Giải thích

"Repo lớn" có thể là ba vấn đề khác nhau, và mỗi vấn đề có công cụ riêng:

| Vấn đề | Công cụ | Ý chính |
|---|---|---|
| Có file nhị phân lớn, đổi thường xuyên | **Git LFS** | Repo chỉ giữ một con trỏ nhỏ, nội dung nằm ở kho khác |
| Lịch sử quá dài, clone lâu | **Partial clone**, shallow clone | Tải nội dung cũ khi cần, hoặc không tải |
| Quá nhiều thư mục, chỉ cần vài cái | **Sparse checkout** | Chỉ hiện các thư mục đã chọn |
| Cần dùng repo khác ở đúng một phiên bản | **Submodule** | Ghi lại commit của repo kia |

## Monorepo hay nhiều repo?

**Monorepo** để nhiều project trong một repo: sửa thư viện và nơi dùng nó trong cùng một commit. Đổi lại, cần công cụ để chỉ build và test phần bị ảnh hưởng. Nhiều repo thì mỗi nhóm tự chủ, nhưng thay đổi xuyên repo phải làm nhiều bước và
quản lý phiên bản.

## Vì sao file nhị phân làm Git khổ

Git nén tốt văn bản, vì hai phiên bản gần giống nhau. Ảnh, video, file nén thì mỗi phiên bản gần như lưu trọn. GitHub chặn file lớn hơn 100 MiB.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào. `monorepo.inc` dựng một monorepo có ba ứng dụng; `apps/web/assets.bin` có 4 phiên bản:

```bash
# A monorepo with three apps and some history.
git init -q mono && cd mono
git config uploadpack.allowFilter true
for app in web mobile api; do
    mkdir -p "apps/$app"
    head -c 300000 /dev/urandom > "apps/$app/assets.bin"
    echo "$app" > "apps/$app/main.txt"
done
echo "read me" > README.md
git add . && git commit -q -m "Start"
for i in 1 2 3; do head -c 300000 /dev/urandom > apps/web/assets.bin; git commit -q -am "New assets $i"; done
cd ..
size() { echo "$(( $(du -sk "$1/.git" | cut -f1) / 100 * 100 )) KB"; }
```

## Ví dụ mẫu (I Do)

### Tìm thủ phạm trước

```bash
source ./repo.inc
source "$here/monorepo.inc"
cd mono
git rev-list --objects --all \
    | git cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' \
    | awk '$1 == "blob" {size[$3] += $2; count[$3]++} END {for (f in size) print size[f], count[f] " versions", f}' \
    | sort -rn | head -2
```

```
1200000 4 versions apps/web/assets.bin
300000 1 versions apps/mobile/assets.bin
```

Lệnh này cộng kích thước mọi phiên bản của từng file trong toàn bộ lịch sử. Bốn phiên bản của một file 300 KB chiếm 1,2 MB.

### Ba kiểu clone

```bash
source ./repo.inc
source "$here/monorepo.inc"
url="file://$work/mono"
git clone -q "$url" full
git clone -q --depth 1 "$url" shallow
git clone -q --filter=blob:none "$url" partial
for kind in full shallow partial; do
    echo "$kind: about $(size $kind), $(git -C $kind rev-list --count HEAD) commits"
done
```

```
full: about 1800 KB, 4 commits
shallow: about 1000 KB, 1 commits
partial: about 1000 KB, 4 commits
```

- `--depth 1` (shallow): chỉ có commit cuối. Nhanh, hợp với CI, nhưng `log`, `blame` và gộp nhánh bị hạn chế.
- `--filter=blob:none` (partial): có **đủ commit**, còn nội dung file cũ chỉ tải khi cần xem. Hợp với máy lập trình viên. Cần mạng khi xem bản cũ.

### Chỉ lấy một thư mục

```bash
source ./repo.inc
source "$here/monorepo.inc"
git clone -q --sparse mono work && cd work
git sparse-checkout set apps/api
find . -path ./.git -prune -o -type f -print | sort
echo "commits still complete: $(git rev-list --count HEAD)"
git ls-files | wc -l
```

```
./README.md
./apps/api/assets.bin
./apps/api/main.txt
commits still complete: 4
7
```

Trong thư mục chỉ có `apps/api` và các file ở gốc. Git vẫn biết cả 7 file và 4 commit, nên commit và push như thường.

### Submodule: ghim một phiên bản

```bash
source ./repo.inc
git config --global protocol.file.allow always
git init -q ui && ( cd ui && commit button.txt "v1" "Button v1" )
git init -q shop && cd shop
commit app.txt "v1" "Start"
git submodule --quiet add ../ui libs/ui 2> /dev/null
git commit -q -m "Use ui"

( cd ../ui && commit button.txt "v2" "Button v2" )
echo "shop still uses: $(git -C libs/ui log -1 --format=%s)"
git submodule --quiet update --remote libs/ui 2> /dev/null
git commit -q -am "Update ui"
echo "after an explicit update: $(git -C libs/ui log -1 --format=%s)"
git ls-tree HEAD libs/ui | cut -d' ' -f1,2

cd .. && git clone -q "$work/shop" colleague && cd colleague
echo "files in libs/ui after a plain clone: $(ls libs/ui | wc -l)"
git submodule --quiet update --init 2> /dev/null
echo "after submodule update --init: $(ls libs/ui)"
```

```
shop still uses: Button v1
after an explicit update: Button v2
160000 commit
files in libs/ui after a plain clone: 0
after submodule update --init: button.txt
```

- Repo cha chỉ lưu **mã commit** của repo con (loại `160000 commit`). `ui` có bản v2 mà `shop` vẫn dùng v1 cho tới khi bạn cập nhật và commit.
- Clone thường thì thư mục submodule **rỗng**. Dùng `git clone --recurse-submodules`, hoặc `git submodule update --init`.

### Git LFS

Máy viết bài không cài LFS, nên phần này theo tài liệu và **không chạy**:

```bash
git lfs install
git lfs track "*.psd"       # writes .gitattributes
git add .gitattributes design.psd
git commit -m "Add design"
```

Trong Git chỉ còn một file con trỏ vài dòng, gồm mã băm và kích thước. Ai clone cũng cần cài LFS, và dịch vụ thường tính phí dung lượng cùng băng thông.

## Cùng làm (We Do): lấy ít nhất có thể

Bạn chỉ sửa `apps/mobile` trong một monorepo rất lớn. Điền chỗ trống:

```bash
git clone --filter=____ --____ "$url" work
cd work
git sparse-checkout ____ apps/mobile
```

Gợi ý: một tùy chọn giảm thứ phải **tải**, một tùy chọn giảm thứ phải **hiện ra**.

Đáp án (`you_do.sh`):

```bash
source ./repo.inc
source "$here/monorepo.inc"
git clone -q --filter=blob:none --sparse "file://$work/mono" work && cd work
git sparse-checkout set apps/mobile
ls apps
missing="$(git rev-list --objects --all --missing=print | grep -c '^?')"
echo "file versions not downloaded yet: $missing"
```

```
mobile
file versions not downloaded yet: 7
```

Bảy phiên bản file chưa được tải: các phiên bản cũ và file của ứng dụng khác.

## Tự làm (You Do)

Chọn công cụ cho từng tình huống:

1. Trò chơi có 40 GB ảnh và âm thanh, họa sĩ sửa mỗi ngày.
2. CI chỉ cần chạy test trên commit mới nhất, clone mất 6 phút.
3. Ba sản phẩm dùng chung một thư viện nội bộ, mỗi sản phẩm nâng cấp vào lúc khác nhau.
4. Chạy `big_files.sh` trên một repo của bạn (bỏ hai dòng đầu và `cd mono`). File nào không nên nằm trong Git?

Lời giải: 1) Git LFS. 2) `--depth 1`. 3) Xuất bản thư viện thành package có phiên bản; submodule là phương án khi không có kho package.

# Lỗi hay gặp

## 1. Xóa file lớn và chờ repo nhỏ lại

```bash
source ./repo.inc
git init -q shop && cd shop
head -c 2000000 /dev/urandom > video.mp4
git add . && git commit -q -m "Add video"
git rm -q video.mp4 && git commit -q -m "Remove video"
echo "working folder: $(ls | wc -l) files, .git: about $(( $(du -sk .git | cut -f1) / 1000 )) MB"
```

```
working folder: 0 files, .git: about 2 MB
```

Vì sao: lịch sử vẫn giữ video.

Sửa: viết lại lịch sử bằng `git filter-repo --strip-blobs-bigger-than 10M`, với mọi cảnh báo của bài 028. Rẻ hơn nhiều là chặn từ đầu bằng hook.

## 2. Sửa code trong submodule rồi quên push

Bạn commit trong `libs/ui`, repo cha ghi mã commit mới, nhưng commit đó chỉ có trên máy bạn. Đồng nghiệp nhận lỗi không tìm thấy commit.

Sửa: push repo con trước. Đặt `git config push.recurseSubmodules check` để Git nhắc.

## 3. Dùng shallow clone trên máy lập trình viên

`git blame` chỉ thấy một commit, `git merge` có thể không tìm ra tổ tiên chung.

Sửa: dùng partial clone. Lỡ rồi thì `git fetch --unshallow`.

# Tóm tắt

- Đo trước: file nào, bao nhiêu phiên bản, chiếm bao nhiêu.
- LFS cho file nhị phân lớn; partial clone cho lịch sử dài; sparse checkout cho nhiều thư mục.
- Submodule ghim một commit của repo khác, và rỗng sau khi clone thường.
- Shallow clone để cho CI.
- Xóa file không làm lịch sử nhỏ lại.

Bài tiếp theo: `030-project-repo-governance`, ghép mọi luật thành một repo mẫu.
