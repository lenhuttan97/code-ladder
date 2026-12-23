title: "Bên trong engine: JIT, hidden class và thứ tự thuộc tính"
+ https://v8.dev/docs/hidden-classes
+ https://v8.dev/blog/elements-kinds
+ https://v8.dev/blog/maglev  # compiler tiers

# Mục tiêu

Sau bài này, người học làm được:

1. Mô tả đường đi của một hàm từ mã nguồn tới mã máy trong V8.
2. Giải thích hidden class và vì sao thứ tự thêm thuộc tính có ý nghĩa.
3. Viết object có hình dạng ổn định, chọn `Map` khi khóa là dữ liệu.
4. Phân biệt tối ưu đáng làm với tối ưu theo tin đồn.

# Giải thích

Bài 045 nói object nằm trên heap và biến giữ tham chiếu. Bài này hỏi tiếp: khi viết `user.age`, engine tìm `age` bằng cách nào mà nhanh đến vậy, trong khi object có thể thay đổi bất cứ lúc nào?

## Nhiều tầng biên dịch

V8 dịch hàm thành bytecode rồi chạy ngay. Hàm nào chạy nhiều thì được biên dịch lại thành mã máy, qua các tầng ngày càng tối ưu hơn. Cách này gọi là **JIT** (just-in-time).

Tầng tối ưu dựa vào **phỏng đoán**: "tham số này từ trước tới giờ luôn là số". Đoán sai thì mã tối ưu bị bỏ, hàm quay về tầng dưới. Việc quay về gọi là **deoptimization**.

## Hidden class

Mỗi object có một bản mô tả hình dạng: thuộc tính nào, nằm ở ô thứ mấy. V8 gọi bản này là map; tên thường gặp là **hidden class**. Object có cùng thuộc tính, thêm theo **cùng thứ tự**, thì dùng chung một hidden class.

Tại chỗ viết `point.x`, engine nhớ: "hình dạng này thì `x` ở ô 0". Lần sau gặp đúng hình dạng đó thì lấy luôn ô 0. Chỗ nhớ đó là **inline cache**. Gặp nhiều hình dạng thì phải kiểm tra nhiều khả năng, gặp quá nhiều thì phải tra chậm.

# Ví dụ

Hai file đầu dùng hàm nội bộ của V8 (`%HaveSameMap`), chỉ có khi chạy với cờ `--allow-natives-syntax`. Dùng để quan sát, không dùng trong code thật.

## Ví dụ mẫu (I Do): khi nào hai object cùng hình dạng?

@@code shapes.js

@@out shapes.js

1. `lan` và `minh` thêm `name` rồi `age`: cùng hình dạng.
2. `swapped` có đúng hai thuộc tính đó, khác thứ tự: khác hình dạng.
3. Chỉ `minh` có `city` thì hai object rẽ nhánh. Thêm `city` cho `lan` thì chúng gặp lại nhau, vì đi cùng một đường.
4. `delete` ở giữa đẩy object sang kiểu lưu như từ điển, chậm hơn khi đọc.

## Có đáng quan tâm không?

`measure.mjs` cộng `x + y` của 1000 điểm, lặp nhiều lần. Một bên mọi điểm cùng hình dạng, bên kia có 40 hình dạng:

```
one shape  : 1.7 ms
forty shapes: 10.7 ms
```

Chênh khoảng 5 lần (Node.js 22, một máy, ba lần chạy cho kết quả tương tự). Nhưng tổng cộng là một triệu lần đọc trong 10 ms. Chỉ vòng lặp rất nóng mới cảm nhận được. Một truy vấn cơ sở dữ liệu 5 ms nặng bằng nửa triệu lần đọc như vậy.

## Mảng cũng có loại

@@code arrays.js

@@out arrays.js

Mảng chỉ đi theo một chiều: số nguyên nhỏ, số thực, rồi "bất kỳ". Bỏ phần tử lạ đi cũng không quay lại. `new Array(3)` tạo mảng có lỗ. Dùng `[]` rồi `push`, hoặc `Array.from`.

## Cùng làm (We Do): giữ hình dạng ổn định

Đoạn sau tạo ra hai hình dạng. Sửa để chỉ còn một:

```js
function createPoint(x, y, label) {
  const point = { x, y };
  if (label) point.label = label;
  return point;
}
```

Gợi ý: thuộc tính nào chưa chắc có? Có thể luôn khai báo nó không?

Đáp án (`we_do.mjs`):

@@code we_do.mjs

@@out we_do.mjs

Mọi điểm đều có `label`, đôi khi là `null`. Lý do chính để viết vậy là người đọc thấy ngay object gồm những gì. Nhanh hơn là phần thưởng thêm.

## Tự làm (You Do)

1. Dự đoán rồi kiểm tra bằng `%HaveSameMap`: `{ a: 1 }` và `{ a: 'one' }` có cùng hình dạng không?
2. Đếm từ trong văn bản. Dùng `Map` thay cho object và giải thích lý do.
3. Chạy `node --trace-deopt measure.mjs | head -20`. Tìm một dòng có ghi lý do deoptimization.

Lời giải bài 2:

@@code you_do.mjs

Bài 1: thường là cùng hình dạng, vì hidden class nói về tên và vị trí. V8 có ghi thêm loại giá trị của ô nên kết quả có thể đổi theo phiên bản; hãy tin kết quả trên máy bạn.

# Lỗi hay gặp

## 1. Dùng object làm từ điển cho dữ liệu người dùng

@@code misconception_object_as_map.mjs

@@out misconception_object_as_map.mjs

Vì sao: object nào cũng có sẵn `constructor` từ prototype, nên số đếm thành một chuỗi vô nghĩa. Thêm nữa, mỗi khóa mới lại tạo một hình dạng mới. Sửa: `Map` cho khóa là dữ liệu, object cho cấu trúc biết trước.

## 2. Sắp lại thuộc tính khắp dự án "cho nhanh"

Phần lớn code chạy vài lần mỗi yêu cầu. Sửa: đo bằng `--cpu-prof` trước. Chỉ xem lại hình dạng object ở vòng lặp nóng.

## 3. Kết luận từ benchmark vài dòng

Engine có thể xóa hẳn phép tính không ai dùng kết quả, hoặc chưa kịp tối ưu hàm. Sửa: làm nóng trước, dùng kết quả, chạy nhiều lần, và thử trên chương trình thật.

## 4. Học thuộc mẹo của V8 mấy năm trước

Engine đổi liên tục; nhiều lời khuyên cũ như "tránh `try/catch`" không còn đúng. Sửa: xem ngày của bài viết và đo lại trên phiên bản đang dùng.

# Tóm tắt

- Hàm chạy nhiều được biên dịch lại dựa trên phỏng đoán; đoán sai thì quay về.
- Cùng thuộc tính, cùng thứ tự thì cùng hidden class.
- Khai báo đủ thuộc tính ngay từ đầu; tránh `delete` ở chỗ nóng.
- `Map` cho khóa là dữ liệu.
- Viết cho dễ đọc trước, đo rồi mới tối ưu.

Bài tiếp theo: `049-language-evolution`, tính năng mới của ngôn ngữ tới từ đâu.
=====QUIZ
# Quiz: Bên trong engine

Trả lời mà không mở lại bài.

1. JIT là gì? Vì sao engine không biên dịch tối ưu mọi hàm ngay từ đầu?
2. Deoptimization xảy ra khi nào? Cho một ví dụ.
3. `{ a: 1, b: 2 }` và `{ b: 2, a: 1 }` có chung hidden class không? Vì sao?
4. Inline cache nhớ điều gì, và điều gì làm nó kém hiệu quả?
5. Đếm số lần xuất hiện của từ do người dùng nhập. Vì sao object thường cho kết quả sai với từ `constructor`?
6. Mảng `[1, 2, 3]` nhận thêm `'x'` rồi bỏ `'x'` ra. Loại của mảng có trở lại như cũ không?
7. Đồng nghiệp muốn sắp lại thứ tự thuộc tính trong 300 file. Bạn hỏi gì?
8. Vì sao benchmark `for` rỗng một triệu vòng không cho biết gì nhiều?

<details><summary>Đáp án gợi ý</summary>

1. Biên dịch trong lúc chạy. Tối ưu tốn thời gian và cần dữ liệu về cách hàm được dùng, nên chỉ đáng làm với hàm chạy nhiều.
2. Khi phỏng đoán sai, ví dụ hàm luôn nhận số bỗng nhận chuỗi.
3. Không. Hidden class phụ thuộc thứ tự thêm thuộc tính.
4. Nhớ hình dạng đã gặp và vị trí của thuộc tính. Gặp nhiều hình dạng ở cùng một chỗ thì kém hiệu quả.
5. `constructor` đã có sẵn từ prototype, nên phép đếm bắt đầu từ một hàm thay vì 0. Dùng `Map`.
6. Không. Loại của mảng chỉ đi theo một chiều.
7. Profile có chỉ ra chỗ nào nóng không? Không có số đo thì thay đổi đó chỉ tạo rủi ro.
8. Engine có thể bỏ hẳn vòng lặp vì không ai dùng kết quả.

</details>
