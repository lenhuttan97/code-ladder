# Quiz: Regex trong Java

Trả lời mà không mở lại bài.

1. Kiểm tra ô nhập mã bưu chính gồm đúng 6 chữ số: dùng `matches` hay `find`? Viết mẫu dưới dạng chuỗi Java.
2. `"a1b22".replaceAll("\\d+", "#")` cho gì?
3. `"3.14".split(".").length` bằng bao nhiêu, vì sao?
4. `"<i>a</i><i>b</i>"` với `<i>(.*)</i>`: nhóm 1 là gì? Viết lại để lấy `a`.
5. Gọi `matcher.group()` ngay sau khi tạo `matcher` thì sao?
6. Viết mẫu cho tên người Việt gồm chữ cái và dấu cách.
7. Vì sao `(.*),(.*),(.*);` nguy hiểm với chuỗi dài không có dấu `;`? Viết lại.
8. `text.replaceAll("X", userInput)` có rủi ro gì khi `userInput` là `"$100"`?

<details><summary>Đáp án gợi ý</summary>

1. `matches`, `"\\d{6}"`. `find` sẽ chấp nhận cả số dài hơn.
2. `a#b#`.
3. 0. `.` khớp mọi ký tự nên mọi phần đều rỗng và bị bỏ.
4. `a</i><i>b`. Dùng `<i>([^<]*)</i>` hoặc `.*?`.
5. `IllegalStateException`: phải gọi `find` hoặc `matches` trước.
6. `"[\\p{L} ]+"`.
7. Có rất nhiều cách chia để thử. `([^,]*),([^,]*),([^,]*);`.
8. `$1` bị hiểu là nhóm số 1. Dùng `Matcher.quoteReplacement`.

</details>
