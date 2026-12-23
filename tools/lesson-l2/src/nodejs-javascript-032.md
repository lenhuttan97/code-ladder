title: Mini-project: tải nhiều nguồn cùng lúc
+ https://developer.mozilla.org/en-US/docs/Web/API/AbortController
+ https://nodejs.org/docs/latest-v22.x/api/timers.html#timers-promises-api

# Mục tiêu

Sau bài này, người học làm được:

1. Gọi nhiều nguồn cùng lúc, có giới hạn, và hiển thị kết quả theo thứ tự ban đầu.
2. Để một nguồn hỏng không làm mất kết quả của nguồn khác.
3. Đặt giới hạn thời gian và **hủy** lời gọi quá hạn bằng `AbortController`.
4. Viết test cho thứ tự, giới hạn và lỗi mà không cần mạng.

# Giải thích

Trang tổng quan cần thời tiết, tin tức, chứng khoán và một câu nói hay. Bốn nguồn độc lập, nguồn nào cũng có thể chậm hoặc hỏng.

Yêu cầu:

1. Gọi cùng lúc, nhưng không quá `limit` lời gọi.
2. Mỗi lời gọi có giới hạn thời gian; lỗi thì thử lại vài lần.
3. Trả về kết quả của **mọi** nguồn, đúng thứ tự đưa vào.
4. Báo tiến độ ngay khi từng nguồn xong.

## Thứ tự xong và thứ tự hiển thị

Nguồn nào nhanh thì xong trước, và thứ tự đó thay đổi mỗi lần chạy. Người xem thì muốn bố cục cố định. Cách giải: mỗi việc nhớ **chỉ số** của nó và ghi kết quả vào đúng ô, `results[index] = ...`, không dùng `push`.

## Hết giờ khác với đã hủy

`Promise.race` với một timer chỉ khiến **ta** ngừng chờ. Lời gọi kia vẫn chạy, vẫn giữ kết nối. **`AbortController`** gửi tín hiệu hủy: hàm nhận `signal` và tự dừng. `fetch` và nhiều API của Node.js hỗ trợ sẵn `signal`.

# Ví dụ

## Ví dụ mẫu (I Do): `fetchAll.mjs`

@@code fetchAll.mjs

Lý do của từng quyết định:

- Mỗi nguồn là `{ name, load }`. `load` là một **hàm**, vì thử lại nghĩa là phải gọi lại (bài 029).
- `fetchOne` không bao giờ thất bại: nó trả về `{ ok: false, error }`. Nhờ vậy `Promise.all` luôn chạy trọn.
- `limit` công nhân cùng lấy việc từ biến `next`, như bài 030.
- `finally(() => clearTimeout(timer))`: không dọn timer thì chương trình còn treo lại chờ nó dù đã xong việc.

Dùng thử với nguồn giả (`demo.mjs`). `node:timers/promises` có sẵn hàm chờ hỗ trợ `signal`:

@@code demo.mjs

@@out demo.mjs

Phần trên vạch là thứ tự **xong**; phần dưới là thứ tự **đưa vào**. `news` lỗi một lần rồi thành công. `stocks` hết giờ cả hai lần, và ba nguồn còn lại vẫn đủ.

## Cùng làm (We Do): test giới hạn

```js
let active = 0;
let busiest = 0;
const load = async () => {
  active += 1;
  busiest = ____;
  await wait(3);
  ____;
};
await fetchAll(/* 7 sources using load */, { limit: 3 });
assert.____(busiest, 3);
```

Gợi ý: kiểm tra `busiest <= 3` có phát hiện được code chạy từng cái một không?

Đáp án nằm trong `fetchAll.test.mjs`: `Math.max(busiest, active)`, `active -= 1`, `equal`.

@@code fetchAll.test.mjs

## Tự làm (You Do)

1. Thêm thời gian chờ tăng dần giữa các lần thử lại (bài 030).
2. Cho phép người dùng bấm "Hủy tất cả": `fetchAll` nhận thêm `signal` từ ngoài. Các nguồn chưa bắt đầu xử lý thế nào?
3. Chỉ thử lại lỗi mạng và hết giờ, không thử lại lỗi 404. Thêm tùy chọn `shouldRetry(error)`.
4. Thay nguồn giả bằng `fetch('https://...', { signal })`. Nhớ rằng `fetch` **không** ném lỗi khi máy chủ trả về 404 hay 500; phải tự kiểm tra `response.ok`.

Gợi ý bài 2: trong `worker`, dừng vòng lặp khi `signal.aborted`, và ghi kết quả `{ ok: false }` cho những nguồn còn lại, để người đọc biết chúng bị hủy chứ không phải bị quên.

# Lỗi hay gặp

@@code misconceptions.mjs

Kết quả của `misconceptions.mjs`:

@@out misconceptions.mjs

1. **Dùng `push` để gom kết quả.** Kết quả nằm theo thứ tự xong, nên thời tiết hiện vào ô tin tức.
2. **Tưởng `race` hủy việc còn lại.** Nó vẫn chạy ngầm. Cần `AbortController`.
3. **Dùng `Promise.all` trên các lời gọi có thể thất bại.** Một nguồn hỏng làm mất cả trang. Bọc từng nguồn lại, hoặc dùng `allSettled`.
4. **Thử lại vô hạn.** Máy chủ đang quá tải sẽ không bao giờ hồi phục. Luôn có số lần tối đa.

# Tóm tắt

- Ghi kết quả theo chỉ số để giữ thứ tự.
- Mỗi nguồn tự báo thành công hay lỗi, không ném ra ngoài.
- Giới hạn số lời gọi đồng thời, thời gian chờ và số lần thử lại.
- Hết giờ thì phải hủy bằng `AbortController`, không chỉ ngừng chờ.

Bài tiếp theo: `033-debugging-and-testing`, tìm lỗi có phương pháp và viết test đầu tiên.
=====QUIZ
# Quiz: Tải nhiều nguồn

Trả lời mà không mở lại bài.

1. Vì sao `results[index] = value` đúng còn `results.push(value)` sai trong trường hợp này?
2. `Promise.race([load(), timeout(100)])` trả về lỗi hết giờ. `load()` lúc đó ra sao?
3. Vì sao `load` phải là hàm chứ không phải một Promise có sẵn?
4. `fetchOne` trả về `{ ok: false }` thay vì ném lỗi. Điều gì xảy ra nếu nó ném?
5. Quên `clearTimeout` thì triệu chứng nhìn thấy là gì?
6. `await fetch(url)` nhận mã 500. Nó có ném lỗi không? Phải làm gì?
7. Một test cho `limit` chỉ kiểm tra `busiest <= 3`. Nó bỏ sót lỗi nào?
8. 12 nguồn, mỗi nguồn 100 ms, `limit` là 4. Ước lượng tổng thời gian.

<details><summary>Đáp án gợi ý</summary>

1. Thứ tự hoàn thành thay đổi; chỉ số thì cố định theo đầu vào.
2. Vẫn chạy tiếp, chỉ là không ai chờ nó nữa.
3. Thử lại cần gọi lại từ đầu. Promise chỉ chạy một lần.
4. `Promise.all` thất bại ngay và mất kết quả của các nguồn khác.
5. Chương trình đã in xong nhưng chưa thoát cho tới khi timer hết hạn.
6. Không. Kiểm tra `response.ok` rồi tự ném lỗi.
7. Code chạy từng cái một (`busiest` bằng 1).
8. 3 lượt, khoảng 300 ms.

</details>
