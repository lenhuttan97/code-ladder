---
title: ""Capstone: dạy lại một chủ đề cơ sở dữ liệu""
track: database/core
level: L4
prereqs:
  - tracks/database/core/L4-master/033-b-tree-internals
  - tracks/database/core/L4-master/034-mvcc-wal-concepts
  - tracks/database/core/L4-master/035-sql-vs-nosql
  - tracks/database/core/L4-master/036-choosing-a-db
  - tracks/database/core/L4-master/037-capacity-planning
status: verified
scene3d: null
sources:
  - https://use-the-index-luke.com/sql/anatomy/the-tree  # content check for the index demo
  - https://sqlite.org/lang_transaction.html  # content check for the transaction demo
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn một câu hỏi vừa đủ nhỏ cho bài giảng 5 phút.
2. Dựng một ví dụ chạy được, in ra con số khiến người mới bất ngờ.
3. Viết lời giảng có dự đoán, giải thích và kiểm tra lại.
4. Tự chấm bài giảng theo sáu tiêu chí rồi sửa.

# Giải thích

Bài 033 đến 037 đi vào bên trong cơ sở dữ liệu. Muốn biết mình hiểu thật chưa, hãy giải thích cho người chưa biết. Chỗ nào bạn phải nói "thì nó cứ thế thôi", chỗ đó cần đọc lại.

## Một bài giảng, một câu hỏi

"Giải thích về index" quá rộng. "Vì sao thêm một index mà truy vấn nhanh hơn hàng nghìn lần?" thì vừa. Nếu bạn cần chữ "và" để nói câu hỏi, hãy tách thành hai bài.

## Khung năm bước

1. **Tình huống**: một việc người nghe từng gặp.
2. **Dự đoán**: hỏi trước khi chạy. Người đã đoán sẽ nhớ kết quả lâu hơn người chỉ xem.
3. **Chạy**: ví dụ ngắn, in ra con số.
4. **Giải thích**: nối con số với cơ chế. Từ mới nào xuất hiện thì giải thích ngay lúc đó.
5. **Kiểm tra**: một câu hỏi mà người nghe phải tự nói ra đáp án.

## Biết mình bỏ gì

Dạy người mới là chọn thứ không nói. Tách trang, độ đầy trang, thống kê đều đúng và đều nên để dành. Hãy nói "bên trong còn chi tiết, hôm nay chưa cần" thay vì nói sai cho gọn.

# Ví dụ

## Ví dụ mẫu (I Do): bài giảng 5 phút về index

**Câu hỏi**: vì sao có index thì tìm nhanh hơn hẳn?

Ví dụ (`teaching_demo.py`) đếm số lần nhìn vào dữ liệu thay vì đo thời gian, vì thời gian mỗi máy mỗi khác:

```python
import random


def find_by_scanning(rows, wanted):
    looks = 0
    for row in rows:
        looks += 1
        if row == wanted:
            return looks
    return looks


def find_in_sorted(rows, wanted):
    looks, low, high = 0, 0, len(rows) - 1
    while low <= high:
        looks += 1
        middle = (low + high) // 2
        if rows[middle] == wanted:
            return looks
        if rows[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return looks


if __name__ == "__main__":
    for size in [10, 1_000, 100_000]:
        phones = list(range(size))
        random.Random(1).shuffle(phones)
        wanted = phones[-1]
        print(f"{size:>7} rows: scan {find_by_scanning(phones, wanted):>6} looks, "
              f"sorted {find_in_sorted(sorted(phones), wanted)} looks")
```

```
     10 rows: scan     10 looks, sorted 3 looks
   1000 rows: scan   1000 looks, sorted 9 looks
 100000 rows: scan 100000 looks, sorted 17 looks
```

Lời giảng, kèm lý do của từng quyết định:

> "Bạn có danh sách 100 000 số điện thoại, không theo thứ tự. Tìm một số thì phải nhìn bao nhiêu dòng?"

*Mở bằng tình huống. Chưa nhắc chữ index.*

> "Đoán xem: nếu danh sách đã sắp thứ tự, cần nhìn mấy dòng? 50 000? 1000? 100? Viết ra giấy nhé."

*Bắt người nghe cam kết một con số. Đa số đoán quá cao.*

> "Kết quả là 17. Mỗi lần nhìn dòng ở giữa, ta bỏ được một nửa số còn lại. 100 000 chia đôi 17 lần là còn 1."

*Con số trước, cơ chế sau.*

> "Index của cơ sở dữ liệu là một bản sao đã sắp thứ tự của một cột, kèm chỉ dẫn tới hàng gốc. Nó được chia thành trang nên còn ít bước hơn nữa; chi tiết đó để hôm khác."

*Đặt tên sau khi người nghe đã hiểu ý. Nói rõ chỗ đang giản lược.*

> "Hay nhầm: vậy cứ thêm index cho mọi cột? Không. Mỗi lần thêm hàng, mọi bản sao đã sắp đều phải cập nhật."

*Một hiểu lầm, sửa ngay.*

> "Câu cuối: danh sách tăng từ 100 000 lên 200 000 thì mỗi cách cần thêm bao nhiêu lần nhìn?"

*Đáp án: quét thêm 100 000, tra trên danh sách đã sắp thêm khoảng 1. Ai trả lời được là đã hiểu cơ chế.*

## Cùng làm (We Do): sửa một bài giảng chưa đạt

Bạn của bạn viết bài về giao dịch:

> "Giao dịch đảm bảo ACID. Atomicity là tính nguyên tử, Consistency là tính nhất quán, Isolation là tính cô lập, Durability là tính bền vững. Luôn dùng giao dịch nhé."

Mọi câu đều đúng, và người mới không học được gì. Dùng đoạn chạy được sau (`transfer_demo.py`) để viết lại:

```python
import sqlite3

conn = sqlite3.connect(":memory:", isolation_level=None)
conn.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
conn.execute("INSERT INTO accounts VALUES ('Lan', 100), ('Minh', 0)")


def transfer(use_transaction):
    if use_transaction:
        conn.execute("BEGIN")
    try:
        conn.execute("UPDATE accounts SET balance = balance - 30 WHERE name = 'Lan'")
        raise RuntimeError("power cut")
    except RuntimeError:
        if use_transaction:
            conn.execute("ROLLBACK")


def total():
    return conn.execute("SELECT SUM(balance) FROM accounts").fetchone()[0]


transfer(use_transaction=True)
print("with a transaction, total:", total())
transfer(use_transaction=False)
print("without a transaction, total:", total())
```

```
with a transaction, total: 100
without a transaction, total: 70
```

Điền vào khung:

```
Câu hỏi:     Vì sao chuyển tiền phải nằm trong giao dịch?
Tình huống:  ____
Dự đoán:     ____
Con số:      ____
Giải thích:  ____
Kiểm tra:    ____
```

Đáp án tham khảo:

```
Câu hỏi:     Vì sao chuyển tiền phải nằm trong giao dịch?
Tình huống:  Lan chuyển 30 cho Minh. Vừa trừ tiền Lan xong thì mất điện.
Dự đoán:     Tổng tiền của hai người lúc này là bao nhiêu?
Con số:      Có giao dịch: 100. Không có: 70, mất 30.
Giải thích:  Giao dịch gộp hai câu UPDATE thành một việc: xong cả hai hoặc coi như chưa làm.
Kiểm tra:    Đặt hàng gồm trừ kho và tạo đơn. Không có giao dịch thì có thể hỏng kiểu nào?
```

Chỉ còn một chữ trong ACID, tính nguyên tử, và nó xuất hiện dưới dạng một chuyện đã xảy ra.

## Tự làm (You Do): bài giảng của bạn

1. Chọn một câu hỏi. Vài gợi ý: vì sao truy vấn khoảng nhanh (033)? Vì sao báo cáo không thấy đơn vừa commit (034)? Vì sao đổi tên sản phẩm lại phải sửa nhiều nơi (035)?
2. Viết ví dụ dưới 40 dòng, in ra con số. Chạy hai lần phải ra cùng kết quả.
3. Viết lời giảng theo năm bước rồi giảng cho một người chưa biết. Ghi lại câu họ hỏi.
4. Chấm bằng `rubric.py`, sửa những mục còn thiếu, giảng lại.

```python
CRITERIA = [
    "one question, said in one sentence",
    "the learner predicts before running",
    "the demo runs and prints numbers",
    "every new word is explained when it first appears",
    "one wrong idea is shown and corrected",
    "the learner answers a question at the end",
]


def missing(answers):
    """`answers` holds one True/False per criterion."""
    if len(answers) != len(CRITERIA):
        raise ValueError(f"expected {len(CRITERIA)} answers, got {len(answers)}")
    return [name for name, ok in zip(CRITERIA, answers) if not ok]


if __name__ == "__main__":
    print(missing([True, False, True, True, False, True]))
```

```
['the learner predicts before running', 'one wrong idea is shown and corrected']
```

Ví dụ trên là một bài giảng quên hỏi dự đoán và quên chỉ ra hiểu lầm.

# Lỗi hay gặp

## 1. Mở đầu bằng định nghĩa

"Index là cấu trúc dữ liệu B-tree cân bằng..." Người mới gặp ba từ lạ trong một câu, và chưa biết vì sao phải quan tâm. Sửa: tình huống và con số trước, tên gọi sau.

## 2. Dạy hết những gì mình biết

Bài về index mà kèm luôn tách trang, index che phủ và thống kê thì người nghe không giữ được gì. Sửa: một câu hỏi. Phần còn lại ghi vào danh sách bài sau.

## 3. Đơn giản tới mức sai

"Index làm mọi truy vấn nhanh hơn" dễ nhớ và sai: ghi sẽ chậm đi, còn truy vấn lấy gần hết bảng thì không cần index. Sửa: nói phạm vi, ví dụ "nhanh hơn khi tìm ít hàng trong bảng lớn".

## 4. Hỏi "mọi người hiểu chưa?"

Ai cũng gật. Sửa: đưa một tình huống mới và nghe họ trả lời. Câu trả lời sai cho bạn biết phải giảng lại chỗ nào.

# Tóm tắt

- Một bài giảng trả lời một câu hỏi, nói được trong một câu.
- Tình huống, dự đoán, chạy, giải thích, kiểm tra.
- Con số trước, thuật ngữ sau.
- Giản lược thì nói rõ là giản lược, và không nói sai.
- Chỗ bạn không giải thích nổi là chỗ cần học lại.

Đây là bài cuối của `database/core`. Hai track đi tiếp là `database/postgresql` và `database/mysql`; `database/redis` dành cho mô hình key-value.
