---
title: "Worktree: nhiều nhánh, nhiều thư mục, một repo"
track: git/core
level: L3
prereqs:
  - tracks/git/core/L2-mid/015-stash
status: verified
scene3d: null
sources:
  - https://git-scm.com/docs/git-worktree
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Mở thêm một thư mục làm việc cho nhánh khác mà không đụng việc đang dở.
2. Nói được thứ gì dùng chung, thứ gì riêng giữa các worktree.
3. Dọn worktree đúng cách.
4. Chia việc cho nhiều AI agent, mỗi agent một worktree.

# Giải thích

Bạn đang sửa dở mười file thì có lỗi gấp trên `main`. Bài 015 dùng `stash`: cất đi, đổi nhánh, sửa, quay lại, lấy ra. Cách đó ổn với việc ngắn, nhưng phải chờ build lại mỗi lần đổi nhánh, và không thể chạy hai bản cùng lúc.

**Worktree** là một thư mục làm việc nữa, gắn với cùng kho Git. Mỗi thư mục mở một nhánh.

## Chung và riêng

| Dùng chung | Riêng từng worktree |
|---|---|
| Commit, nhánh, tag | File trong thư mục |
| Remote và cấu hình | Vùng stage |
| Stash | Nhánh đang mở (`HEAD`) |

So với clone lần hai: worktree không chép lại lịch sử, và commit ở thư mục này thấy ngay ở thư mục kia.

Một nhánh chỉ được mở ở **một** worktree. Nếu hai thư mục cùng mở `main`, commit ở bên này sẽ khiến bên kia trông như vừa bị sửa hết.

# Ví dụ

Mỗi script nạp `repo.inc`: tạo thư mục tạm, cố định ngày giờ, và bỏ qua cấu hình Git của máy bạn. Vì vậy chạy thử không ảnh hưởng repo nào.

## Ví dụ mẫu (I Do): sửa gấp khi đang làm dở

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git switch -q -c add-search
echo "half done" >> app.txt

git worktree add -q -b hotfix ../shop-hotfix main
cd ../shop-hotfix
commit app.txt "fixed" "Fix price"
cd ../shop

echo "unfinished work is untouched: $(git status --short)"
git worktree list | sed "s#$work/##g"
echo "hotfix is visible here: $(git log -1 --format=%s hotfix)"
```

```
unfinished work is untouched:  M app.txt
shop        dc9531e [add-search]
shop-hotfix 6ee09ca [hotfix]
hotfix is visible here: Fix price
```

- `worktree add -b hotfix ../shop-hotfix main`: tạo nhánh `hotfix` từ `main`, mở ở thư mục bên cạnh.
- Đặt worktree **ngoài** thư mục repo, hoặc trong một thư mục đã được ignore. Đặt bên trong mà không ignore thì nó hiện ra như file mới.
- Phần đang dở ở `app.txt` vẫn nguyên.

### Thứ dùng chung và thứ không có

`shared_and_separate.sh`:

```bash
source ./repo.inc
git init -q shop && cd shop
echo ".env" > .gitignore
commit app.txt "v1" "Start"
git add .gitignore && git commit -q -m "Ignore .env"
echo "PORT=8000" > .env
echo "wip" >> app.txt && git stash push -q -m "from the main folder"
git worktree add -q -b feature ../shop-feature

cd ../shop-feature
echo "ignored files are not copied: $(ls -A | grep -c '^.env$' || true)"
echo "stash is shared: $(git stash list)"
```

```
ignored files are not copied: 0
stash is shared: stash@{0}: On main: from the main folder
```

File bị ignore như `.env`, `node_modules`, `.venv` **không** có trong worktree mới. Phải chép hoặc cài lại. Còn stash thì chung: `git stash pop` ở đây có thể lấy ra việc cất từ thư mục khác.

## Cùng làm (We Do): hai agent, hai thư mục

Hai AI agent làm hai tính năng. Chung một thư mục thì agent này đổi nhánh sẽ kéo file của agent kia đi. Điền chỗ trống:

```bash
for task in search checkout; do
    git worktree ____ -b "agent/$task" "../shop-$task"
done
# both agents work and commit in their own folder
for task in search checkout; do
    git merge --no-ff "agent/$task"
    git worktree ____ "../shop-$task"
    git branch -d "agent/$task"
done
```

Gợi ý: nếu xóa nhánh trước khi gỡ worktree thì Git nói gì?

Đáp án (`agents.sh`):

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"

for task in search checkout; do
    git worktree add -q -b "agent/$task" "../shop-$task"
done
( cd ../shop-search && commit search.txt "search" "Add search" ) &
( cd ../shop-checkout && commit checkout.txt "checkout" "Add checkout" ) &
wait

for task in search checkout; do
    git merge -q --no-ff "agent/$task" -m "Merge agent/$task"
    git worktree remove "../shop-$task"
    git branch -q -d "agent/$task"
done
ls
git worktree list | wc -l
```

```
app.txt
checkout.txt
search.txt
1
```

Hai agent commit song song được, vì mỗi bên có vùng stage riêng. Xung đột vẫn có thể xảy ra **lúc gộp**, nên giao cho mỗi agent những file khác nhau. Nhớ cả tài nguyên ngoài Git: hai bản cùng chạy cần hai cổng và hai database.

## Tự làm (You Do)

1. Mở bản `v1` ở một thư mục riêng để so với hiện tại, không tạo nhánh. Gợi ý: `--detach`.
2. Gỡ worktree đó khi trong nó có file chưa commit. Git phản ứng thế nào?
3. Trong một project của bạn, viết script `new-task <tên>`: tạo worktree, chép `.env`, cài thư viện.

Lời giải bài 1 và 2 (`you_do.sh`):

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "price=10" "Start"
git tag v1
commit app.txt "price=12" "Change price"

git worktree add -q --detach ../shop-v1 v1
diff ../shop-v1/app.txt app.txt || true
echo "note" > ../shop-v1/notes.txt
git worktree remove ../shop-v1 2>&1 | sed "s#$work/##g" | cut -d, -f1 || true
git worktree remove --force ../shop-v1
git worktree list | wc -l
```

```
1a2
> price=12
fatal: '../shop-v1' contains modified or untracked files
1
```

Git từ chối gỡ để bạn không mất `notes.txt`. Xem lại file đó rồi mới dùng `--force`.

# Lỗi hay gặp

## 1. Mở một nhánh ở hai nơi

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git worktree add ../copy main 2>&1 | tail -1 | sed "s#$work/##g"
exit 1
```

```
fatal: 'main' is already used by worktree at 'shop'
```

Sửa: tạo nhánh mới bằng `-b`, hoặc `--detach` nếu chỉ cần xem.

## 2. Xóa thư mục bằng `rm -rf`

```bash
source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git worktree add -q -b hotfix ../shop-hotfix
rm -rf ../shop-hotfix
git worktree list | sed "s#$work/##g"
git branch -D hotfix 2>&1 | sed "s#$work/##g" || true
git worktree prune
git branch -D hotfix | cut -d' ' -f1-3
```

```
shop        dc9531e [main]
shop-hotfix dc9531e [hotfix] prunable
error: cannot delete branch 'hotfix' used by worktree at 'shop-hotfix'
Deleted branch hotfix
```

Vì sao: Git vẫn ghi sổ rằng `hotfix` đang mở ở đó, nên không cho xóa nhánh.

Sửa: dùng `git worktree remove`. Lỡ xóa tay rồi thì chạy `git worktree prune`. Trước khi `rm -rf`, nhớ rằng việc chưa commit trong đó mất luôn.

## 3. Dùng `git stash` khi có nhiều worktree

Vì stash dùng chung, `pop` có thể lấy nhầm việc của thư mục hoặc agent khác.

Sửa: đã có worktree thì hiếm khi cần stash; commit tạm trên nhánh của mình. Buộc phải dùng thì đặt tên bằng `-m` và lấy ra đúng mục đó.

# Tóm tắt

- Worktree cho mỗi nhánh một thư mục, chung một kho commit.
- Vùng stage và file là riêng; nhánh, stash, cấu hình là chung.
- File bị ignore phải tự chép hoặc cài lại.
- Gỡ bằng `git worktree remove`, dọn sổ bằng `prune`.
- Mỗi AI agent một worktree, mỗi agent một nhóm file.

Bài tiếp theo: `027-branch-protection`, luật mà không ai bỏ qua được.
