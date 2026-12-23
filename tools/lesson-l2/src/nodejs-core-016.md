title: Lỗi tiến trình và tắt êm
+ https://nodejs.org/docs/latest-v22.x/api/process.html
+ https://nodejs.org/docs/latest-v22.x/api/http.html#servercloseidleconnections

# Mục tiêu

Sau bài này, người học làm được:

1. Dự đoán mã thoát của tiến trình trong từng tình huống.
2. Giải thích vì sao sau `uncaughtException` phải thoát thay vì chạy tiếp.
3. Viết phần tắt êm: ngừng nhận request mới, làm nốt việc dở, đóng kết nối, rồi thoát.
4. Đặt giới hạn thời gian cho việc tắt.

# Giải thích

Bài 014 ghi log những gì xảy ra trong chương trình. Bài này nói về lúc chính **tiến trình** kết thúc. Có hai kiểu:

- **Ngoài ý muốn**: một lỗi không ai bắt.
- **Có người yêu cầu**: mỗi lần triển khai bản mới, Docker, Kubernetes hay systemd gửi tín hiệu `SIGTERM`, chờ một lúc (Docker mặc định 10 giây), rồi mới giết hẳn bằng `SIGKILL`. Phím `Ctrl+C` gửi `SIGINT`.

Không xử lý `SIGTERM` thì tiến trình tắt ngay lập tức. Khách đang bấm "Thanh toán" lúc đó nhận về lỗi mất kết nối, còn đơn hàng thì có thể đã lưu một nửa.

## Lỗi không ai bắt

Khi một lỗi lọt tới tận ngoài cùng, chương trình đang ở trạng thái **không rõ**: có thể một biến đã đổi mà biến kia chưa, một khóa chưa được mở. Chạy tiếp là phục vụ khách bằng dữ liệu có thể đã hỏng. Cách đúng: ghi log, tắt êm, và để công cụ quản lý khởi động một tiến trình **mới, sạch**.

`uncaughtException` là cơ hội ghi lại lời cuối, không phải là một `catch` khổng lồ.

# Ví dụ

## Ví dụ mẫu (I Do)

### Mã thoát

@@code crash.mjs

Kết quả của `crash.mjs`:

@@out crash.mjs

- Lỗi không bắt và Promise không ai bắt đều cho mã 1, và chương trình dừng ngay.
- `process.exitCode = 3` đặt mã nhưng để việc đang dở chạy xong. `process.exit(3)` cắt ngang tất cả, kể cả log chưa kịp ghi. Ưu tiên cách đầu.

### Tắt êm

`shutdown.mjs`:

@@code shutdown.mjs

Thứ tự các bước là phần quan trọng:

1. `stopping` chặn việc tắt hai lần khi người dùng bấm `Ctrl+C` liên tục.
2. Hẹn giờ thoát cưỡng bức. `.unref()` để cái hẹn này không tự nó giữ tiến trình sống.
3. `server.close` ngừng nhận kết nối mới và **chờ** các kết nối đang mở. Trình duyệt giữ kết nối lại để dùng tiếp (keep-alive), nên sau khi trả lời xong, kết nối vẫn mở và `close` vẫn chờ. Vì vậy cứ 50 ms ta đóng những kết nối vừa thành rảnh. Gọi `closeIdleConnections` **một lần** là chưa đủ: lúc đó request còn đang chạy nên kết nối chưa rảnh.
4. Đóng cơ sở dữ liệu **sau cùng**, vì các request dở dang còn cần nó.
5. Đặt `exitCode` rồi để tiến trình tự kết thúc khi không còn việc.

Server dùng nó (`app.mjs`), mỗi request mất 150 ms:

@@code app.mjs

`demo.mjs` thử ba tình huống thật: gửi request, rồi gửi tín hiệu khi request đang chạy.

@@out demo.mjs

- **Tình huống 1**: request dở dang vẫn nhận `order saved`, request mới bị từ chối, mã thoát 0.
- **Tình huống 2**: request treo mãi, nên sau 400 ms phải thoát cưỡng bức với mã 1.
- **Tình huống 3**: có bug. Request khác vẫn được trả lời, nhưng mã 1 cho công cụ quản lý biết đây là sự cố.

## Cùng làm (We Do): thêm hàng đợi công việc

Ứng dụng còn có một `worker` đang xử lý hàng đợi, với phương thức `worker.stop()` chờ xong việc hiện tại. Điền thứ tự:

```js
cleanUp: async () => {
  await ____;
  await ____;
}
```

với hai việc `database.close()` và `worker.stop()`.

Gợi ý: việc đang xử lý trong worker có cần cơ sở dữ liệu không?

Đáp án: `worker.stop()` trước, `database.close()` sau. Quy tắc chung: đóng theo thứ tự **ngược** với lúc mở.

## Tự làm (You Do)

1. Thêm địa chỉ `/ready` trả về 503 ngay khi bắt đầu tắt, để bộ cân bằng tải ngừng gửi khách tới.
2. Bấm `Ctrl+C` lần thứ hai thì thoát ngay lập tức. Sửa hàm nào?
3. Chạy `node app.mjs`, tìm số tiến trình bằng `pgrep -f app.mjs`, rồi gửi `kill <số>`. So với `kill -9 <số>`.

Gợi ý: (1) xuất trạng thái `stopping` ra ngoài. (2) Khi `stopping` đã là `true` và lý do là `SIGINT` thì gọi `process.exit(1)`. (3) `-9` là `SIGKILL`: không chương trình nào bắt được, nên không có dòng log nào.

# Lỗi hay gặp

1. **`process.on('uncaughtException', console.error)` rồi chạy tiếp.** Chương trình không chết nhưng có thể đã hỏng, và lỗi thành chuyện thường ngày. Ghi log rồi thoát.
2. **Dùng `process.exit()` trong hàm xử lý `SIGTERM`.** Request đang chạy mất ngay, chẳng khác gì không xử lý.
3. **Quên giới hạn thời gian.** Một request treo làm tiến trình không bao giờ tắt, cho tới khi bị `SIGKILL` và mất luôn phần dọn dẹp.
4. **Chạy qua `npm start` trong Docker.** `npm` là tiến trình nhận tín hiệu, và việc nó chuyển tiếp không phải lúc nào cũng như ý. Chạy thẳng: `CMD ["node", "app.mjs"]`.

# Tóm tắt

- Lỗi không bắt cho mã thoát 1; hãy ghi log và thoát, đừng cố chạy tiếp.
- `SIGTERM` là lời báo trước. Dùng nó để làm nốt việc dở.
- Ngừng nhận mới, chờ request, dọn dẹp ngược thứ tự mở, rồi thoát.
- Luôn có giới hạn thời gian.
- Dùng `process.exitCode`, tránh `process.exit()`.

Bài tiếp theo: `017-project-log-cli`, công cụ đọc log có test và log có cấu trúc.
=====QUIZ
# Quiz: Lỗi tiến trình và tắt êm

Trả lời mà không mở lại bài.

1. Mã thoát 0 và khác 0 có ý nghĩa gì với Docker hay script gọi chương trình?
2. Vì sao không nên chạy tiếp sau `uncaughtException`?
3. `process.exit(1)` và `process.exitCode = 1` khác nhau thế nào?
4. Xếp đúng thứ tự: đóng cơ sở dữ liệu; ngừng nhận request mới; chờ request đang chạy; hẹn giờ thoát cưỡng bức.
5. Triển khai bản mới lúc nào cũng có vài khách báo lỗi. Nghi ngờ điều gì?
6. `server.close()` gọi rồi mà tiến trình mãi không thoát. Nêu hai nguyên nhân.
7. Vì sao cái hẹn giờ cưỡng bức có `.unref()`?
8. `SIGTERM`, `SIGINT` và `SIGKILL`: cái nào không bắt được?

<details><summary>Đáp án gợi ý</summary>

1. 0 là thành công; khác 0 là thất bại, công cụ có thể khởi động lại hoặc dừng quy trình.
2. Trạng thái không còn đáng tin; có thể tiếp tục ghi dữ liệu hỏng.
3. `exit` cắt ngang ngay; `exitCode` chỉ đặt mã và để việc dở chạy xong.
4. Hẹn giờ; ngừng nhận; chờ; đóng cơ sở dữ liệu.
5. Không xử lý `SIGTERM`: request đang chạy bị cắt.
6. Kết nối keep-alive đang rảnh, `setInterval` chưa xóa, request treo, hoặc kết nối cơ sở dữ liệu chưa đóng.
7. Để nó không giữ tiến trình sống khi mọi việc đã xong.
8. `SIGKILL`.

</details>
