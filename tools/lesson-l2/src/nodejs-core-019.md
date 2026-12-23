title: Worker threads: đưa việc nặng ra khỏi luồng chính
+ https://nodejs.org/docs/latest-v22.x/api/worker_threads.html
+ https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop

# Mục tiêu

Sau bài này, người học làm được:

1. Nhận ra việc nào cần worker thread, việc nào chỉ cần `async`.
2. Gửi việc và nhận kết quả bằng `postMessage`.
3. Giải thích dữ liệu được **sao chép**, **chuyển giao** hay **dùng chung** giữa các luồng.
4. Dùng một nhóm worker (pool) thay vì tạo worker mới cho mỗi việc.

# Giải thích

`nodejs/javascript#031` cho thấy một vòng lặp nặng làm đứng mọi thứ, và `async` không giúp được. Bài 018 dùng tiến trình con, nhưng khởi động chậm và mỗi cái một bộ nhớ riêng. **Worker thread** nằm ở giữa: một luồng JavaScript nữa, **trong cùng** tiến trình, có vòng lặp sự kiện của riêng nó.

| Việc | Dùng |
|---|---|
| chờ mạng, đọc file, hỏi cơ sở dữ liệu | `async/await`; worker không giúp gì |
| tính toán lâu bằng JavaScript (nén, xử lý ảnh, phân tích dữ liệu) | worker thread |
| chạy chương trình khác | tiến trình con |

Mốc thô: một đoạn tính toán giữ luồng chính quá vài chục mili giây trong server thì nên xem xét đưa ra worker.

## Luồng không dùng chung biến

Mỗi worker có biến riêng, khác với thread của Java. Chúng gửi tin nhắn cho nhau, và dữ liệu đi theo một trong ba cách:

- **Sao chép** (mặc định): an toàn, nhưng tốn thời gian với dữ liệu lớn.
- **Chuyển giao**: vùng nhớ đổi chủ, không sao chép; bên gửi mất quyền dùng.
- **Dùng chung** (`SharedArrayBuffer`): nhanh nhất, nhưng hai bên ghi cùng lúc thì hỏng nếu không dùng `Atomics`.

# Ví dụ

## Ví dụ mẫu (I Do)

### Đếm số nguyên tố

`prime_worker.mjs` nghe tin nhắn, tính, rồi trả lời:

@@code prime_worker.mjs

`demo.mjs` gửi việc và vẫn rảnh tay:

@@code demo.mjs

@@out demo.mjs

Đồng hồ vẫn chạy đều trong lúc tính. Nếu gọi thẳng `countPrimes` trên luồng chính thì `ticks` là 0. `terminate()` tắt worker; quên nó thì chương trình không thoát, vì worker còn đang nghe.

### Ba cách đưa dữ liệu

@@code copying.mjs

Kết quả của `copying.mjs`:

@@out copying.mjs

- Bản gốc không đổi: worker nhận một bản sao. `Date`, `Map`, `Set` sao chép được.
- Hàm thì không gửi được.
- Tham số thứ hai của `postMessage` là danh sách **chuyển giao**. Sau đó, mảng ở bên gửi có 0 byte.

### Dùng chung bộ nhớ

@@code shared.mjs

Kết quả của `shared.mjs`:

@@out shared.mjs

`counters[0] += 1` gồm ba bước: đọc, cộng, ghi. Hai luồng cùng đọc một giá trị thì mất một lần cộng, nên kết quả thường **nhỏ hơn** 400 000 và mỗi lần chạy một khác. `Atomics.add` làm cả ba bước liền một mạch.

### Nhóm worker

Tạo một worker mất vài chục mili giây. Dùng lại chúng thì tốt hơn (`pool.mjs`):

@@code pool.mjs

- Việc nhiều hơn worker thì xếp hàng.
- Worker ném lỗi không bắt thì nó **chết**. Nhóm báo lỗi cho đúng việc đó, rồi tạo worker khác thay thế.
- Kích thước hợp lý: gần bằng số lõi CPU, lấy bằng `os.availableParallelism()`. Nhiều hơn nữa thì các luồng chỉ tranh nhau.

## Cùng làm (We Do): chia một việc lớn

Đếm số nguyên tố tới 4 triệu bằng 4 worker. Chia đều thành bốn đoạn bằng nhau có tốt không?

```js
const ranges = [[1, 1_000_000], [1_000_001, 2_000_000], ...];
const counts = await Promise.all(ranges.map((range) => pool.____(range)));
const total = counts.____((sum, count) => sum + count, 0);
```

Gợi ý: kiểm tra một số lớn tốn nhiều bước hơn kiểm tra một số nhỏ. Worker nào xong sau cùng?

Đáp án: `run`, `reduce`. Chia đều chưa tốt, vì đoạn cuối nặng nhất và ba worker kia ngồi chờ. Chia thành **nhiều đoạn nhỏ**, ví dụ 40 đoạn, để ai xong thì lấy tiếp. (`prime_worker.mjs` phải sửa để nhận một khoảng.)

## Tự làm (You Do)

1. Đọc `pool.test.mjs` rồi tự viết lại `WorkerPool` mà không nhìn lời giải.
2. Thêm giới hạn thời gian: việc nào quá `ms` thì tắt worker đó và tạo cái mới. Vì sao không thể chỉ "hủy" một vòng lặp đang chạy?
3. Đo: tính bằng 1, 2, 4, 8 worker. Từ số nào thì không nhanh hơn nữa?

@@code pool.test.mjs

Bài 2: luồng đang bận tính toán không đọc tin nhắn, nên không nghe được lệnh hủy. Chỉ `terminate()` từ bên ngoài mới dừng được nó.

# Lỗi hay gặp

1. **Dùng worker để gọi API hay cơ sở dữ liệu.** Những việc đó đã không chặn luồng chính. Worker chỉ thêm chi phí.
2. **Tạo worker mới cho mỗi request.** Dùng nhóm.
3. **Quên nghe sự kiện `error`.** Worker chết, việc không bao giờ có kết quả, và request treo mãi.
4. **Gửi qua lại dữ liệu rất lớn.** Thời gian sao chép có thể lớn hơn thời gian tính. Chuyển giao `ArrayBuffer`, hoặc chỉ gửi đường dẫn file để worker tự đọc.
5. **Cộng dồn vào bộ nhớ dùng chung mà không có `Atomics`.** Sai lệch ngẫu nhiên, rất khó tái hiện.

# Tóm tắt

- Worker thread dành cho **tính toán**, không dành cho việc chờ.
- Dữ liệu mặc định được sao chép; mảng byte thì chuyển giao được.
- Bộ nhớ dùng chung cần `Atomics`.
- Dùng nhóm worker có kích thước gần bằng số lõi CPU, và thay worker đã chết.
- Chia việc thành nhiều phần nhỏ để các luồng bận đều nhau.

Bài tiếp theo: `020-cluster-pm2`, chạy nhiều bản của cả server.
=====QUIZ
# Quiz: Worker threads

Trả lời mà không mở lại bài.

1. Việc nào cần worker: gọi 100 API; tạo ảnh thu nhỏ bằng JavaScript; đọc file 1 GB bằng stream; giải mã một thuật toán nén tự viết?
2. Gửi `{ user }` sang worker rồi worker sửa `user.name`. Bên gửi có thấy không?
3. Sau khi **chuyển giao** một `ArrayBuffer`, bên gửi còn dùng được không? Lợi ích là gì?
4. Vì sao `shared[0] += 1` từ nhiều luồng cho kết quả sai?
5. Nhóm có 4 worker, bạn gửi 10 việc. Chuyện gì xảy ra với 6 việc còn lại?
6. Máy có 8 lõi. Tạo 100 worker tính toán có nhanh hơn 8 không?
7. Worker ném lỗi không bắt. Nó còn nhận việc tiếp được không?
8. Vì sao không gửi tin nhắn "dừng lại" cho một worker đang chạy vòng lặp dài?

<details><summary>Đáp án gợi ý</summary>

1. Tạo ảnh và giải nén: tính toán bằng JavaScript. Hai việc kia là chờ I/O.
2. Không: worker nhận bản sao.
3. Không. Không phải sao chép, nên rất nhanh với dữ liệu lớn.
4. Đọc, cộng, ghi là ba bước; hai luồng có thể chen vào nhau. Dùng `Atomics.add`.
5. Xếp hàng, chờ worker rảnh.
6. Không: chỉ 8 luồng chạy thật cùng lúc, thêm nữa chỉ tốn bộ nhớ và chuyển ngữ cảnh.
7. Không, luồng đó kết thúc. Phải tạo cái mới.
8. Nó chỉ đọc tin nhắn khi vòng lặp sự kiện rảnh. Phải `terminate()`.

</details>
