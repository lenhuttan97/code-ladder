title: Tiến trình con: gọi chương trình khác từ Node.js
+ https://nodejs.org/docs/latest-v22.x/api/child_process.html

# Mục tiêu

Sau bài này, người học làm được:

1. Chọn đúng giữa `execFile`, `spawn` và `fork`.
2. Đưa dữ liệu vào `stdin`, đọc `stdout`, `stderr` và mã thoát.
3. Giải thích và tránh lỗ hổng chèn lệnh (command injection).
4. Giới hạn thời gian và xử lý khi chương trình không tồn tại.

# Giải thích

Nhiều việc đã có sẵn chương trình làm rất tốt: `ffmpeg` đổi video, `git` quản lý mã nguồn, `pg_dump` sao lưu dữ liệu. Node.js gọi chúng như một **tiến trình con**: chương trình riêng, bộ nhớ riêng, chạy song song với bạn.

Hai bên nói chuyện qua ba ống, và chúng chính là stream của bài 009:

```text
Node.js ── stdin ──> chương trình ── stdout ──> Node.js   (kết quả)
                                  └─ stderr ──> Node.js   (thông báo, lỗi)
                                  └─ mã thoát              (0 là thành công)
```

| Hàm | Dùng khi |
|---|---|
| `execFile` | chạy xong mới cần kết quả, đầu ra nhỏ (mặc định giới hạn 1 MB) |
| `spawn` | đầu ra lớn hoặc cần đọc dần; chạy lâu |
| `fork` | chạy một file Node.js khác và trao đổi tin nhắn |
| `exec` | chạy một câu lệnh **qua shell**; tránh dùng, lý do ở dưới |

Mỗi tiến trình con tốn vài chục mili giây để khởi động và bộ nhớ riêng, nên đừng tạo một cái cho mỗi request.

# Ví dụ

## Ví dụ mẫu (I Do)

### Chờ kết quả, và đọc dần

@@code demo.mjs

Kết quả của `demo.mjs`:

@@out demo.mjs

Tham số luôn là một **mảng**, mỗi phần tử một tham số. Không cần thêm dấu nháy cho tên file có khoảng trắng. `process.execPath` là đường dẫn tới chính `node` đang chạy.

### Đủ cả ba ống

@@code pipe.mjs

Kết quả của `pipe.mjs`:

@@out pipe.mjs

- `child.stdin.end(input)` gửi dữ liệu rồi **đóng** ống. Quên đóng thì `sort` chờ mãi.
- Đọc `stdout` và `stderr` **cùng lúc**. Nếu không ai đọc một ống, nó đầy và chương trình con đứng lại.
- Chương trình không tồn tại thì có sự kiện `error` (`ENOENT`), không phải mã thoát.
- Chờ `close` chứ không phải `exit`: khi `exit` xảy ra, dữ liệu trong ống có thể chưa đọc hết.

### Lỗ hổng chèn lệnh

Người dùng gửi tên file là `menu.txt; echo HACKED`:

@@code injection.mjs

Kết quả của `injection.mjs`:

@@out injection.mjs

`exec` đưa cả chuỗi cho shell, và shell hiểu dấu `;` là bắt đầu một lệnh mới. Thay `echo HACKED` bằng lệnh xóa dữ liệu thì hậu quả rõ rồi. `execFile` và `spawn` không qua shell, nên tham số chỉ là chữ. Cùng ý với tham số ràng buộc của SQL: tách **lệnh** khỏi **dữ liệu**.

### Giới hạn thời gian

@@code timeout.mjs

Kết quả của `timeout.mjs`:

@@out timeout.mjs

### Trao đổi tin nhắn với `fork`

`fork_child.mjs` nhận việc và trả lời:

@@code fork_child.mjs

`fork.mjs`:

@@code fork.mjs

@@out fork.mjs

`disconnect()` đóng kênh tin nhắn; quên nó thì tiến trình con còn chờ và không thoát.

## Cùng làm (We Do): nén một file

Gọi `gzip` để nén, giữ file gốc, quá 30 giây thì dừng:

```js
await promisify(____)('gzip', ['--keep', '--force', ____], { ____: 30_000 });
```

với `fileName` là biến do người dùng chọn.

Gợi ý: nếu tên file bắt đầu bằng dấu `-` thì `gzip` hiểu nó là gì?

Đáp án: `execFile`, `'--', fileName`, `timeout`. Dấu `--` báo "từ đây trở đi là tên file, không phải tùy chọn". Không có shell vẫn chưa đủ nếu chương trình hiểu nhầm tham số.

## Tự làm (You Do)

Lời giải nằm trong `you_do.mjs`, kiểm tra bằng `you_do.test.mjs`.

1. `linesOf(command, args)`: async generator trả ra từng dòng **trong lúc** lệnh đang chạy. Người dùng `break` giữa chừng thì phải tắt tiến trình con.
2. `runAll(commands, limit)`: chạy nhiều lệnh, tối đa `limit` cái cùng lúc, trả về mã thoát theo thứ tự.

@@code you_do.mjs

Test dùng lệnh `yes`, in mãi không dừng: nếu quên tắt, chương trình sẽ treo.

# Lỗi hay gặp

1. **Ghép chuỗi vào `exec`.** Dùng `execFile` hoặc `spawn` với mảng tham số. Tùy chọn `shell: true` cũng mở lại đúng lỗ hổng đó.
2. **Chỉ nghe `stdout`.** Nhiều chương trình như `ffmpeg` viết mọi thứ ra `stderr`. Không cần thì đặt `stdio: ['ignore', 'pipe', 'inherit']`.
3. **Đầu ra lớn với `execFile`.** Vượt giới hạn thì lỗi `ERR_CHILD_PROCESS_STDIO_MAXBUFFER`. Chuyển sang `spawn`.
4. **Không kiểm tra mã thoát.** `spawn` không ném lỗi khi lệnh thất bại. Phải tự xem `code !== 0`.
5. **Để lại tiến trình mồ côi.** Khi chương trình chính tắt, tiến trình con có thể vẫn chạy. Gọi `child.kill()` trong phần tắt êm (bài 016).

# Tóm tắt

- `execFile` cho lệnh ngắn, `spawn` cho luồng dữ liệu, `fork` cho một file Node.js khác.
- Tham số là mảng, không qua shell; thêm `--` trước tên file của người dùng.
- Xử lý cả ba: sự kiện `error`, mã thoát, và `stderr`.
- Luôn có giới hạn thời gian, và tắt tiến trình con khi không cần nữa.

Bài tiếp theo: `019-worker-threads`, chạy song song mà không cần tiến trình mới.
=====QUIZ
# Quiz: Tiến trình con

Trả lời mà không mở lại bài.

1. Chọn hàm: (a) lấy tên nhánh git hiện tại; (b) chuyển một video 2 GB và hiện tiến độ; (c) chạy `report.mjs` và nhận object kết quả.
2. Người dùng nhập `a.png; rm -rf ~`. Dòng nào nguy hiểm, và vì sao? `exec('convert ' + name)` hay `execFile('convert', [name])`.
3. `spawn` một lệnh không tồn tại. Lỗi đến bằng cách nào?
4. Lệnh thất bại với mã 2 nhưng chương trình báo "xong". Thiếu kiểm tra gì?
5. Chương trình con treo vì bạn gửi dữ liệu qua `stdin` mà nó cứ chờ thêm. Quên gì?
6. Vì sao nên chờ sự kiện `close` thay vì `exit`?
7. Tên file là `--help`. Chuyện gì xảy ra, và chặn thế nào?
8. Vì sao không nên `fork` một tiến trình cho mỗi request HTTP?

<details><summary>Đáp án gợi ý</summary>

1. (a) `execFile`; (b) `spawn`; (c) `fork`.
2. `exec`: shell hiểu `;` là lệnh mới. `execFile` coi cả chuỗi là một tham số.
3. Sự kiện `error` với `code` là `ENOENT`.
4. Mã thoát trong sự kiện `close`.
5. `child.stdin.end()`.
6. Khi `close`, các ống đã đọc hết.
7. Chương trình coi nó là tùy chọn. Đặt `--` trước nó.
8. Khởi động chậm và tốn bộ nhớ; nhiều request sẽ làm cạn máy.

</details>
