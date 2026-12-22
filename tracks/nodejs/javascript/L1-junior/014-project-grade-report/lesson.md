---
title: "Mini-project: bảng điểm lớp học"
track: nodejs/javascript
level: L1
prereqs:
  - tracks/nodejs/javascript/L1-junior/011-arrays
  - tracks/nodejs/javascript/L1-junior/012-array-methods
  - tracks/nodejs/javascript/L1-junior/013-higher-order-functions
status: verified
scene3d: null
sources:
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/toFixed
  - https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/padEnd
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

- Chia một báo cáo thành các hàm nhỏ, mỗi hàm một câu hỏi.
- Dùng mảng lồng nhau để giữ tên và điểm của từng học sinh.
- Tính trung bình, xếp hạng, lọc và định dạng thành bảng thẳng cột.
- Kiểm tra từng hàm bằng dữ liệu nhỏ đã biết đáp án.

# Giải thích

Bài này ghép các bài 011–013. Đầu vào là danh sách học sinh kèm điểm từng môn; đầu ra là bảng xếp hạng và danh sách cần giúp thêm.

## 1. Dữ liệu

Mỗi học sinh là một mảng `[tên, [các điểm]]`. Cách này tạm dùng được, nhưng `student[1]` không nói lên điều gì. Bài 015 thay bằng object.

Tách ngay khi nhận để code đọc được: `const [name, scores] = student;`. Cách viết này gán phần tử thứ nhất vào `name`, thứ hai vào `scores`; bài 016 học kỹ.

## 2. Mỗi câu hỏi một hàm

| Câu hỏi | Hàm | Dùng |
|---|---|---|
| Trung bình bao nhiêu? | `average(scores)` | `reduce` |
| Ai xếp thứ mấy? | `rank(students)` | `map`, `sort` |
| Ai dưới 5? | `needHelp(rows)` | `filter`, `map` |
| In thế nào? | `format(rows)` | `map`, `join` |

`console.log` chỉ nằm ở chương trình chính. Hàm tính toán trả về giá trị, nhờ vậy kiểm tra được.

## 3. Làm tròn chỉ khi hiển thị

`toFixed(1)` trả về **chuỗi** đã làm tròn, như `"8.3"`. Làm tròn sớm rồi mới xếp hạng thì 8,34 và 8,26 thành bằng nhau. Giữ số gốc tới lúc in.

# Ví dụ

Các file nằm trong `code/`; `bash code/run.sh` chạy và kiểm tra tất cả.

## Ví dụ mẫu (I Do): `grade_report.js`

```js
const students = [
  ["Lan", [9, 8, 8]],
  ["Minh", [5, 4, 5]],
  ["Hoa", [10, 9, 7]],
  ["Tú", []],
];

function average(scores) {
  if (scores.length === 0) {
    return 0;
  }
  return scores.reduce((sum, score) => sum + score, 0) / scores.length;
}

function rank(rows) {
  return rows
    .map(([name, scores]) => [name, average(scores)])
    .sort((a, b) => b[1] - a[1]);
}

function format(rows) {
  return rows
    .map(([name, score], index) => `${index + 1}. ${name.padEnd(6)}${score.toFixed(1)}`)
    .join("\n");
}

function needHelp(rows) {
  return rows.filter(([name, score]) => score < 5).map(([name]) => name);
}

const ranking = rank(students);
console.log(format(ranking));
console.log("Cần giúp thêm:", needHelp(ranking).join(", "));
```

Kết quả:

```text
1. Hoa   8.7
2. Lan   8.3
3. Minh  4.7
4. Tú    0.0
Cần giúp thêm: Minh, Tú
```

Vì sao viết thế này?

- `average` xử lý mảng rỗng trước. Bỏ dòng này, Tú có trung bình `0 / 0 = NaN`, và `NaN` làm hỏng cả việc sắp xếp.
- `map` đã tạo mảng mới, nên gọi `sort` sau đó không đụng tới `students`.
- `([name, scores]) => ...` tách phần tử ngay ở tham số.
- `padEnd(6)` thêm dấu cách cho đủ 6 ký tự để cột điểm thẳng hàng.
- `format` trả về một chuỗi nhiều dòng thay vì tự in.

## Cùng làm (We Do): `we_do_subjects.js`

Yêu cầu: tính trung bình **từng môn**. Các môn theo thứ tự `["Toán", "Văn", "Anh"]`, điểm của mỗi học sinh theo đúng thứ tự đó.

Điền các chỗ trống. Gợi ý: với môn thứ `i`, cần lấy điểm thứ mấy của mỗi học sinh?

```js
function subjectAverages(subjects, table) {
  return subjects.map((subject, i) => {
    const column = table.map((scores) => ____);
    const total = column.reduce(____);
    return `${subject}: ${____}`;
  });
}
```

Đáp án (`we_do_subjects.js`):

```js
function subjectAverages(subjects, table) {
  return subjects.map((subject, i) => {
    const column = table.map((scores) => scores[i]);
    const total = column.reduce((sum, score) => sum + score, 0);
    return `${subject}: ${(total / column.length).toFixed(1)}`;
  });
}

const table = [
  [9, 8, 8],
  [5, 4, 5],
  [10, 9, 7],
];
console.log(subjectAverages(["Toán", "Văn", "Anh"], table).join("\n"));
```

Kết quả:

```text
Toán: 8.0
Văn: 7.0
Anh: 6.7
```

`map` lồng trong `map`: vòng ngoài đi qua môn, vòng trong gom một cột. Đặt tên `column` giúp hiểu ngay đang có gì trong tay.

## Tự làm (You Do)

1. **`you_do_1_grade.js`** — viết `grade(score)`: từ 8 là `Giỏi`, từ 6.5 là `Khá`, từ 5 là `Trung bình`, còn lại `Yếu`. Đổi mảng `[8.7, 6.5, 4.9]`. Kết quả: `[ 'Giỏi', 'Khá', 'Yếu' ]`.
2. **`you_do_2_best_subject.js`** — với `["Toán", "Văn", "Anh"]` và điểm `[7, 9, 8]`, in môn cao nhất. Kết quả: `Văn`. Gợi ý: `Math.max(...scores)` nhận các phần tử của mảng làm đối số.
3. **`you_do_3_ties.js`** — cùng điểm thì cùng hạng, người sau nhảy hạng: `[["A", 9], ["B", 9], ["C", 7]]` cho `1 A`, `1 B`, `3 C`. Gợi ý: hạng của ai đó là số người điểm **cao hơn** cộng 1.

# Lỗi hay gặp

## 1. Chia cho mảng rỗng

Đoạn này ra `NaN` (`wrong_empty_average.js`):

```js
const scores = [];
const total = scores.reduce((sum, score) => sum + score, 0);
console.log(total / scores.length);
console.log(NaN > 5, NaN < 5);
```

Kết quả:

```text
NaN
false false
```

Vì sao: `0 / 0` là `NaN`, và mọi phép so với `NaN` đều sai, nên học sinh này không vào nhóm nào. Cách sửa: kiểm tra `length === 0` trước.

## 2. Cộng với kết quả của `toFixed`

Đoạn này nối chuỗi (`wrong_to_fixed.js`):

```js
const rounded = (8.26).toFixed(1);
console.log(rounded + 1);
```

Kết quả:

```text
8.31
```

Vì sao: `toFixed` trả về chuỗi `"8.3"`. Cách sửa: chỉ dùng khi hiển thị; cần số thì `Number(...)`.

## 3. Sắp luôn mảng gốc

`students.sort(...)` đổi thứ tự danh sách lớp ở mọi nơi khác đang dùng nó. Cách sửa: `toSorted`, hoặc sắp trên mảng mới do `map` tạo ra như ví dụ mẫu.

# Tóm tắt

- Mỗi câu hỏi một hàm trả về giá trị; in ở một chỗ.
- Xử lý mảng rỗng trước khi chia.
- Làm tròn ở bước hiển thị.
- `map` tạo mảng mới nên sắp tiếp trên đó là an toàn.

Bài tiếp theo: `015-objects` — đặt tên cho từng phần dữ liệu thay vì dùng vị trí.
