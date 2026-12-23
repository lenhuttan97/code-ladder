title: "Chuẩn ECMAScript: dùng tính năng mới mà không liều"
+ https://tc39.es/process-document/  # stages and entrance criteria
+ https://github.com/tc39/proposals/blob/main/finished-proposals.md  # publication years
+ https://nodejs.org/en/about/previous-releases

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc giai đoạn của một đề xuất TC39 và nói nó đáng tin tới đâu.
2. Kiểm tra một tính năng có chạy trên phiên bản Node.js đang dùng không.
3. Phân biệt thứ thêm được bằng polyfill với thứ phải dịch cú pháp.
4. Đặt luật cho đội: khi nào được dùng tính năng mới.

# Giải thích

Bài 048 dặn kiểm tra lại các mẹo cũ vì engine thay đổi. Bản thân ngôn ngữ cũng thay đổi: mỗi năm một ấn bản ECMAScript mới. Ai quyết định, và khi nào bạn nên dùng?

## Các giai đoạn của TC39

TC39 là ủy ban viết chuẩn. Một đề xuất đi qua các giai đoạn:

| Giai đoạn | Nghĩa | Với code của bạn |
|---|---|---|
| 0–1 | nêu vấn đề, tìm hướng | chỉ đọc cho biết |
| 2 | chọn hướng, viết nháp | cú pháp còn đổi |
| 2.7 | thiết kế xong, đang viết bộ kiểm tra | chờ |
| 3 | engine bắt đầu làm | thử nghiệm, có kiểm soát |
| 4 | có ít nhất hai bản cài đặt đạt bộ kiểm tra | vào ấn bản kế tiếp |

Giai đoạn 4 nói về **chuẩn**. Phiên bản Node.js hay trình duyệt của người dùng có hỗ trợ chưa là câu hỏi khác.

## API mới khác cú pháp mới

- **API mới** như `Set.prototype.union`: thiếu thì tự viết thêm được. Đoạn code bù đó là **polyfill**.
- **Cú pháp mới** như `using`: engine cũ không đọc nổi file. Phải **dịch** trước bằng công cụ như TypeScript hoặc Babel.

# Ví dụ

## Ví dụ mẫu (I Do): hỏi chính môi trường chạy

@@code support.mjs

Chạy trên ba phiên bản Node.js bằng Docker (2026-12-22):

| Tính năng (ấn bản) | 22.24.0 | 24.24.0 | 26.15.1 |
|---|---|---|---|
| Set methods (2025) | có | có | có |
| `Promise.try` (2025) | không | có | có |
| `RegExp.escape` (2025) | không | có | có |
| `Array.fromAsync` (2026) | có | có | có |
| `Map.prototype.getOrInsert` (2026) | không | không | có |
| `using` (2027) | không | có | có |
| `Temporal` (2027) | không | không | có |
| decorators (chưa xong) | không | không | không |

Ba điều rút ra:

1. Năm ấn bản không cho biết thứ tự có mặt. `Array.fromAsync` thuộc 2026 mà Node.js 22 đã có, còn `Promise.try` thuộc 2025 thì chưa.
2. Hỏi thẳng môi trường chắc chắn hơn nhớ bảng phiên bản. API thì dùng `typeof`, cú pháp thì thử biên dịch.
3. Decorators đang ở giai đoạn 2.7 vào ngày kiểm tra. TypeScript và nhiều framework đã dùng từ lâu, nên "đang được dùng nhiều" không đồng nghĩa với "đã là chuẩn".

## Dùng khi có, tự làm khi thiếu

@@code escape.mjs

@@out escape.mjs

Dấu chấm trong biểu thức chính quy khớp mọi ký tự, nên tìm `a.b` lại ra cả `axb`. Hàm bọc cho phép dùng bản chuẩn khi có, và chỉ có **một** chỗ để xóa khi không còn hỗ trợ bản cũ.

## Tính năng mới làm code rõ hơn

@@code set_methods.mjs

@@out set_methods.mjs

Trước đây phải viết `[...paid].filter((name) => !shipped.has(name))`. Tên `difference` nói thẳng ý định. Đó là lý do tốt để dùng tính năng mới; "vì nó mới" thì không.

## Cùng làm (We Do): duyệt một yêu cầu

Thư viện của đội hỗ trợ Node.js 22 trở lên. Có người muốn dùng `Temporal` thay `Date`. Điền:

```
Giai đoạn TC39:                    ____
Có trên Node.js 22 không:          ____
Thiếu thì polyfill hay phải dịch:  ____
Cái giá cho người dùng thư viện:   ____
Quyết định:                        ____
```

Đáp án: 4 (ấn bản 2027); không; polyfill được, vì là API; phải tải thêm một gói khá lớn; chưa dùng trong API công khai của thư viện. Một **ứng dụng** chạy trên Node.js 26 thì dùng được ngay, vì bạn kiểm soát môi trường.

## Tự làm (You Do)

1. Chạy `support.mjs` trên máy bạn. Thêm một dòng kiểm tra cho tính năng bạn quan tâm.
2. Viết `getOrInsert(map, key, value)` cho Node.js 22, đúng cả khi giá trị đang có là `undefined`.
3. Chọn một đề xuất ở giai đoạn 3 trong danh sách của TC39. Viết ba câu: nó giải quyết gì, ai cần, thay đổi gì trong code của bạn.

Lời giải bài 2:

@@code you_do.mjs

@@out you_do.mjs

Dùng `has`, không dùng `map.get(key) ?? ...`, vì `undefined` là một giá trị hợp lệ.

# Lỗi hay gặp

## 1. Bọc cú pháp mới trong `if`

@@code broken_syntax.mjs

@@out broken_syntax.mjs

Vì sao: engine đọc cả file trước khi chạy dòng nào, nên `if` không cứu được. Sửa: dịch cú pháp lúc build, hoặc chờ phiên bản hỗ trợ.

## 2. Tự thêm hàm vào prototype có sẵn

@@code misconception_polyfill.mjs

@@out misconception_polyfill.mjs

Vì sao: tên tự đặt có thể trùng với hàm chuẩn sau này nhưng làm việc khác. Chuyện này đã buộc TC39 đổi tên: `contains` thành `includes`, `flatten` thành `flat`. Gán thẳng còn làm `for...in` thấy thêm khóa lạ. Sửa: viết hàm riêng nhận mảng làm tham số.

## 3. Coi giai đoạn 3 là đã xong

Đề xuất giai đoạn 3 vẫn có thể đổi khi engine gặp vấn đề thật, và có cái bị lùi giai đoạn. Sửa: nếu dùng, gom vào một module để thay một chỗ.

## 4. Nhìn bảng tương thích của trình duyệt cho code Node.js

Hai môi trường cập nhật theo lịch khác nhau. Sửa: kiểm tra đúng nơi code sẽ chạy, và ghi yêu cầu vào `engines` trong `package.json`.

# Tóm tắt

- Giai đoạn 4 là vào chuẩn; hỗ trợ ở môi trường của bạn là câu hỏi riêng.
- API thì polyfill được, cú pháp thì phải dịch.
- Kiểm tra bằng `typeof` hoặc thử biên dịch.
- Không gắn hàm tự chế vào prototype có sẵn.
- Dùng tính năng mới khi nó làm code rõ hơn và mọi nơi chạy đều có.

Bài tiếp theo: `050-capstone-teaching`, dạy lại một ý khó của JavaScript.
=====QUIZ
# Quiz: Chuẩn ECMAScript

Trả lời mà không mở lại bài.

1. Giai đoạn 2.7, 3 và 4 khác nhau thế nào?
2. Tính năng đã ở giai đoạn 4 mà chạy trên máy chủ lại báo lỗi. Có mâu thuẫn không?
3. Tính năng nào polyfill được: `Array.prototype.at`, `using`, `Promise.try`, toán tử `?.`? Vì sao?
4. Vì sao đoạn `if (supported) { cú pháp mới }` vẫn làm hỏng cả file?
5. Kể một hậu quả thật của việc các thư viện thêm hàm vào `Array.prototype`.
6. Ứng dụng nội bộ chạy Node.js 26 và thư viện npm công khai: quyết định dùng `Temporal` khác nhau ra sao?
7. `map.get(key) ?? map.set(key, value)` để "lấy hoặc thêm" sai trong trường hợp nào?
8. Viết một luật ngắn cho đội về việc dùng tính năng mới.

<details><summary>Đáp án gợi ý</summary>

1. 2.7: thiết kế xong, đang hoàn thiện bộ kiểm tra. 3: engine cài đặt và thu kinh nghiệm. 4: ít nhất hai bản cài đặt đạt bộ kiểm tra, vào ấn bản kế tiếp.
2. Không. Chuẩn đã có, nhưng phiên bản engine trên máy chủ có thể chưa hỗ trợ.
3. `at` và `Promise.try` là API nên polyfill được. `using` và `?.` là cú pháp nên phải dịch.
4. Engine phân tích cú pháp toàn bộ file trước khi chạy, gặp cú pháp lạ là dừng.
5. TC39 phải tránh tên đã bị chiếm, như `flat` thay cho `flatten`, để không làm hỏng website cũ.
6. Ứng dụng kiểm soát môi trường nên dùng được. Thư viện phải chạy trên mọi phiên bản đã hứa hỗ trợ.
7. Khi giá trị đang lưu là `null` hoặc `undefined`. Ngoài ra `map.set` trả về map, không trả về giá trị.
8. Ví dụ: "Chỉ dùng tính năng giai đoạn 4, có trong mọi phiên bản ghi ở `engines`; ngoại lệ phải nằm sau một module bọc."

</details>
