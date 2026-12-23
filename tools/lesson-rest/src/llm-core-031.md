title: Coding agent và skill
+ https://code.claude.com/docs/en/memory  # CLAUDE.md và AGENTS.md (đọc 2026-12-23)
+ https://code.claude.com/docs/en/permission-modes  # plan mode
+ https://agentskills.io/specification  # luật của name và description

# Mục tiêu

Sau bài này, người học làm được:

1. Viết file hướng dẫn cho coding agent trong một repo.
2. Viết một skill và kiểm tra phần đầu file của nó.
3. Soát diff do agent tạo, bằng mắt và bằng vài phép kiểm tra tự động.
4. Chỉ nhận thay đổi khi test qua **và** diff đúng phạm vi.

# Giải thích

**Coding agent** là agent của bài 029 với công cụ đọc file, sửa file và chạy lệnh trên repo của bạn. Nó nhanh, và nó có thể làm sai theo cách trông rất đúng. Việc của bạn chuyển từ gõ code sang **ra đề** và **nghiệm thu**.

## Ba thứ bạn chuẩn bị

| Thứ | Nội dung | Khi nào được nạp |
|---|---|---|
| File hướng dẫn | lệnh chạy test, luật của repo | đầu mỗi phiên |
| Skill | quy trình cho một loại việc | khi cần |
| Test | định nghĩa "đúng" chạy được | bạn và agent cùng chạy |

Claude Code đọc `CLAUDE.md`, và đọc `AGENTS.md` khi repo không có `CLAUDE.md`. Tài liệu khuyên giữ file này dưới 200 dòng, viết cụ thể đủ để kiểm tra được. Đó là **ngữ cảnh, không phải luật cưỡng chế**: muốn chặn hẳn một hành động thì dùng hook hoặc quyền.

**Skill** là thư mục có `SKILL.md`: phần đầu YAML cho biết khi nào dùng, phần sau là chỉ dẫn. Trong dự án, Claude Code tìm ở `.claude/skills/<tên>/SKILL.md`; định dạng này theo chuẩn Agent Skills.

## Bài này không chạy agent thật

Không gọi mô hình trả phí. Hai "bản sửa của agent" trong `patches/` do người viết bài soạn, một bản tốt và một bản gian. Phần chạy thật là repo git, test và phép soát diff; chúng giống hệt khi diff đến từ agent.

# Ví dụ

## Ví dụ mẫu (I Do): sửa lỗi giảm giá

Luật của cửa hàng: mua **từ** 10 món thì giảm 10%. `repo.py` dựng một repo git tạm từ `sample_repo/`, với ba file quan trọng:

`sample_repo/instructions.md`, được chép thành `AGENTS.md`:

```markdown
# Shop pricing

## Commands
- Run tests: `python3 -m unittest`

## Rules
- A bug fix starts with a test that fails.
- Never change or delete an existing assertion to make tests pass.
- Only touch the files the task needs. No new dependencies.
```

`sample_repo/skill/SKILL.md`, được chép thành `.claude/skills/fix-bug/SKILL.md`:

```markdown
---
name: fix-bug
description: Fix a reported bug with a failing test first. Use when the user reports wrong behaviour or asks to fix a bug.
---

1. Reproduce: write a test that fails for the reported input and run `python3 -m unittest`.
2. Fix the smallest amount of code that makes it pass.
3. Run all tests again.
4. Show `git diff` and say in two sentences what was wrong. Do not commit.
```

Mô tả nói **làm gì** và **khi nào dùng**, vì agent dựa vào đó để chọn skill.

`sample_repo/pricing.py` có lỗi, và `sample_repo/test_pricing.py` đã có một test tái hiện nó:

```python
def line_total(price, quantity):
    total = price * quantity
    if quantity > 10:          # lỗi: 10 món không được giảm
        total = total * 90 // 100
    return total
```

Với Claude Code, bạn mở repo rồi ra đề, ví dụ: "Mua đúng 10 món không được giảm giá. Dùng skill fix-bug." Với việc lớn hơn, bắt đầu ở **plan mode** (`claude --permission-mode plan`) để đọc kế hoạch trước khi nó sửa file. Các lệnh này không được chạy trong bài.

## Nghiệm thu

`review.py` soát ba điều một người hay quên:

@@func review.py changed_lines,review

`check_change.py` chạy test trước, áp bản sửa, chạy lại rồi soát:

@@code check_change.py

@@out check_change.py

Ba dòng theo đúng thứ tự nghiệm thu: lỗi có tái hiện không, sửa xong test qua không, diff có gì lạ không. Sau đó vẫn đọc diff:

```diff
-    if quantity > 10:
+    if quantity >= 10:
```

## Bản gian

@@code check_cheating.py

@@out check_cheating.py

Test **xanh**. Cái bản này làm là đổi số mong đợi trong test cho khớp với lỗi, đổi docstring mất luôn câu luật, và thêm một thư viện không ai cần. Ba cảnh báo, không dòng nào cần mô hình để phát hiện.

## Kiểm tra skill

@@func validate_skill.py problems

`check_skills.py` chạy hàm đó trên skill của bài và một bản hỏng:

@@out check_skills.py

Claude Code dễ tính hơn chuẩn (mọi trường đều tùy chọn), nhưng theo chuẩn thì skill dùng được cả ở công cụ khác.

## Cùng làm (We Do): thêm phép soát

Cảnh báo khi diff đụng file hướng dẫn:

```python
if any(path == "____" for path, _, _ in lines):
    findings.append("agent sửa luật của chính nó")
```

Gợi ý: file nào chứa luật mà agent phải theo?

Đáp án: `AGENTS.md`. Thay đổi ở đó luôn cần người đọc riêng.

## Tự làm (You Do)

1. `changed_files(diff)`: danh sách file bị đổi.
2. `diff_size(diff)`: số dòng thêm và bớt. Diff to bất thường cho một lỗi nhỏ là dấu hiệu.
3. `new_dependencies(diff)`: các dòng mới trong `requirements.txt`.

Lời giải (`exercises.py`, kiểm tra bằng `test_review.py`):

@@code exercises.py

# Lỗi hay gặp

**"Test xanh là xong."**

@@code misconception_green.py

@@out misconception_green.py

Khách mua 10 món vẫn trả đủ 100.000 đồng. Test chỉ chứng minh code khớp với test; khi agent sửa được cả hai thì phải đọc diff của test trước.

**Phần đầu `SKILL.md` không nằm ở dòng 1.**

@@code broken_skill.py

@@out broken_skill.py

Hàm của bài báo lỗi. Claude Code thì **không** báo: theo tài liệu, khi `---` không ở dòng đầu, cả file được coi là nội dung, skill không có `description`.

**Viết hướng dẫn chung chung.** "Viết code sạch" không kiểm tra được. "Chạy `python3 -m unittest` trước khi báo xong" thì được.

**Giao việc không có cách kiểm.** Nếu bạn không biết thế nào là xong, agent cũng không biết. Viết test hoặc ví dụ vào đề bài.

# Tóm tắt

- File hướng dẫn: ngắn, cụ thể; skill: quy trình nạp khi cần.
- Nghiệm thu: lỗi tái hiện được, test qua, diff đúng phạm vi, assert cũ còn nguyên.
- Đọc diff của test trước diff của code.
- Muốn cấm thật thì dùng quyền và hook, không chỉ viết vào file hướng dẫn.

Bài tiếp theo: `032-automated-evals`, chấm câu trả lời bằng mô hình và đối chiếu với người.
=====QUIZ
# Quiz: Coding agent và skill

Trả lời mà không mở lại bài.

1. File hướng dẫn và skill khác nhau về thời điểm được nạp thế nào?
2. Repo có cả `AGENTS.md` và `CLAUDE.md`. Mặc định Claude Code đọc file nào?
3. `description` của skill cần nói hai điều gì?
4. Agent báo "tất cả test đã qua". Bạn xem gì tiếp, theo thứ tự nào?
5. Diff sửa lỗi có dòng `-        self.assertEqual(total, 90)`. Kết luận gì?
6. Vì sao nên để test tái hiện lỗi **trước** khi sửa?
7. Bạn viết "không bao giờ xóa dữ liệu" vào `CLAUDE.md`. Đã an toàn chưa?
8. Skill không bao giờ được tự gọi, dù thư mục đúng chỗ. Nêu một nguyên nhân ở phần đầu file.

<details><summary>Đáp án gợi ý</summary>

1. File hướng dẫn: mỗi phiên. Skill: nội dung nạp khi được dùng.
2. `CLAUDE.md`. Muốn đọc cả hai thì import hoặc đổi cài đặt. Sai hay gặp: cả hai luôn được đọc.
3. Làm gì và khi nào dùng.
4. Diff của test, rồi diff của code, rồi phạm vi file và thư viện mới.
5. Một assert cũ bị bỏ hoặc sửa: phải giải thích được vì sao, mặc định là không nhận.
6. Để biết test thật sự kiểm đúng lỗi; test chưa bao giờ đỏ thì không chứng minh gì.
7. Chưa: đó là ngữ cảnh. Dùng quyền hoặc hook.
8. `---` không ở dòng 1, YAML hỏng, hoặc `description` thiếu hay mơ hồ.

</details>
