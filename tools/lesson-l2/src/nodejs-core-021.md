title: Mini-project: băm cả thư mục bằng nhiều luồng
+ https://nodejs.org/docs/latest-v22.x/api/crypto.html#class-hash

# Mục tiêu

Sau bài này, người học làm được:

1. Tính SHA-256 của file lớn bằng stream, không nạp cả file vào RAM.
2. Chia file cho nhiều worker sao cho chúng bận đều nhau.
3. Chứng minh bản song song cho **cùng** kết quả với bản tuần tự, và đo xem nhanh hơn bao nhiêu.
4. Xử lý file không đọc được mà không mất kết quả của file khác.

# Giải thích

Dự án này ghép stream (009), worker (019) và test (015).

**Hàm băm** biến dữ liệu dài bất kỳ thành một chuỗi ngắn cố định. Đổi một bit thì chuỗi khác hẳn. Nhờ vậy ta kiểm tra được bản sao lưu có nguyên vẹn không, và tìm được các file trùng nội dung dù khác tên.

Yêu cầu:

1. Băm mọi file trong thư mục, gồm cả thư mục con.
2. Dùng nhiều luồng; kết quả theo thứ tự tên file.
3. File lỗi thì ghi nhận lỗi, không dừng cả chương trình.
4. Xuất danh sách mà lệnh `sha256sum --check` đọc được.

## Có thật là cần nhiều luồng không?

Băm vừa **đọc đĩa** (chờ) vừa **tính toán** (CPU). Với SSD, phần tính toán chiếm phần lớn thời gian, nên nhiều luồng có lợi. Với đĩa quay hoặc ổ mạng, đĩa là chỗ nghẽn, và nhiều luồng có thể còn chậm hơn. Vì vậy phải **đo**, không đoán.

## Việc lớn làm trước

Có một file 10 GB và một trăm file nhỏ. Nếu file lớn được lấy ra sau cùng, mọi luồng khác ngồi chờ nó. Lấy file lớn nhất trước thì cuối cùng chỉ còn file nhỏ để lấp chỗ trống.

# Ví dụ

## Ví dụ mẫu (I Do)

### Băm một file

`hash_file.mjs`, dùng chung cho cả hai bản:

@@code hash_file.mjs

Đối tượng `hash` là một stream ghi được, nên `pipeline` nối thẳng vào. File 10 GB cũng chỉ tốn vài chục KB bộ nhớ mỗi lúc.

### Worker

`hash_worker.mjs`:

@@code hash_worker.mjs

Lỗi được gửi về như một **kết quả**. Nếu để nó thành lỗi không bắt, worker sẽ chết, như đã thấy ở bài 019.

### Điều phối

`hasher.mjs`:

@@code hasher.mjs

- Mỗi worker xong một file thì xin file tiếp. Không chia sẵn, nên luồng nhanh tự làm nhiều hơn.
- Kết quả ghi vào `results[index]`, nên thứ tự luôn theo đầu vào.
- Chỉ gửi **đường dẫn** cho worker, không gửi nội dung file.
- Hết việc thì `terminate()`, và Promise của worker đó hoàn thành.

### Đo

`demo.mjs` tạo 12 file, mỗi file 24 MB, trong đó có một cặp trùng nội dung:

@@code demo.mjs

@@out demo.mjs

Thời gian được in riêng ra `stderr`. Chạy 9 lần trên máy viết bài và lấy lần nhanh nhất của mỗi bản (số của bạn sẽ khác):

```
sequential 252 ms, 4 workers 125 ms
```

Phải chạy nhiều lần vì các chương trình khác trên máy làm số đo dao động: có lần bản tuần tự mất hơn 1700 ms.

Nhanh gấp đôi, không phải gấp bốn: khởi động worker tốn thời gian, và các luồng cùng tranh bộ nhớ. File vừa ghi xong còn nằm trong bộ đệm của hệ điều hành, nên phép đo này chưa tính thời gian đọc đĩa thật.

## Cùng làm (We Do): so hai bản sao lưu

Có danh sách băm của tuần trước và tuần này. Tìm file bị đổi, bị thêm, bị xóa:

```js
const before = new Map(oldResults.map(({ path, digest }) => [path, digest]));
const after = new Map(newResults.map(({ path, digest }) => [path, digest]));

const added = [...after.keys()].filter((path) => ____);
const removed = [...before.keys()].filter((path) => ____);
const changed = [...after].filter(([path, digest]) => before.has(path) && ____);
```

Gợi ý: file mới có mặt trong `before` không?

Đáp án: `!before.has(path)`; `!after.has(path)`; `before.get(path) !== digest`.

## Tự làm (You Do)

1. Viết lệnh `node cli.mjs <thư mục>` in danh sách băm, và thoát với mã 1 nếu có file lỗi.
2. In tiến độ `35/120` ra `stderr`. Vì sao không in ra `stdout`?
3. Chạy với 1, 2, 4, 8 worker trên một thư mục lớn của bạn và vẽ bảng thời gian.
4. Thêm test: hai file cùng kích thước nhưng khác nội dung không bị coi là trùng.

Bài 2: người dùng sẽ chuyển `stdout` vào file (`> checksums.txt`); tiến độ lẫn vào đó sẽ làm hỏng danh sách.

Test của dự án (`hasher.test.mjs`):

@@code hasher.test.mjs

Test cuối nhờ một chương trình **khác**, `sha256sum`, xác nhận kết quả. Kiểm tra chéo như vậy bắt được cả lỗi mà cả hai bản của ta cùng mắc.

# Lỗi hay gặp

1. **`readFile` rồi mới băm.** Tám worker, mỗi cái nạp một file 2 GB, là 16 GB RAM. Dùng stream.
2. **Chia sẵn "mỗi worker N file".** Một worker nhận toàn file lớn và mọi người chờ nó. Cho worker tự xin việc.
3. **Gom kết quả bằng `push`.** Thứ tự thay đổi mỗi lần chạy, nên không so được hai lần.
4. **Kết luận "song song nhanh hơn" sau một lần đo trên file nhỏ.** Với vài file nhỏ, khởi động worker tốn hơn cả việc băm. Đo với dữ liệu giống thật, vài lần.
5. **Dùng SHA-256 để lưu mật khẩu.** Nó quá nhanh, nên kẻ tấn công thử được hàng tỷ mật khẩu. Mật khẩu cần hàm chậm có chủ đích như Argon2 hay scrypt.

# Tóm tắt

- Băm bằng stream để bộ nhớ không phụ thuộc kích thước file.
- Worker tự xin việc, việc lớn làm trước.
- Lỗi của một file là một kết quả, không phải sự cố.
- So với bản tuần tự để biết đúng, đo để biết nhanh hơn.

Bài tiếp theo: `022-event-loop-libuv` (bậc L3), bên trong vòng lặp sự kiện của Node.js.
=====QUIZ
# Quiz: Băm song song

Trả lời mà không mở lại bài.

1. Vì sao băm bằng stream thay vì `readFile`? Tính thử với 8 worker và file 2 GB.
2. Vì sao worker gửi lỗi về thay vì để nó ném ra?
3. "Mỗi worker tự xin việc" tốt hơn "chia đều từ đầu" ở điểm nào?
4. Vì sao xử lý file lớn trước?
5. Bản song song chỉ nhanh gấp 2 với 4 luồng. Nêu hai lý do.
6. Làm sao tin rằng bản song song đúng?
7. Hai file khác tên có cùng mã băm. Kết luận gì?
8. Vì sao in tiến độ ra `stderr`?

<details><summary>Đáp án gợi ý</summary>

1. Bộ nhớ: `readFile` cần khoảng 16 GB; stream chỉ vài chục KB cho mỗi luồng.
2. Lỗi không bắt làm worker chết, và mất luôn các việc sau.
3. Luồng nhanh làm nhiều hơn, không ai ngồi chờ.
4. Để cuối cùng chỉ còn việc nhỏ, các luồng xong gần như cùng lúc.
5. Chi phí khởi động worker; tranh chấp đĩa hoặc bộ nhớ; việc không chia đều hoàn toàn.
6. So kết quả với bản tuần tự và với một công cụ độc lập như `sha256sum`.
7. Gần như chắc chắn cùng nội dung.
8. `stdout` dành cho kết quả, có thể được chuyển vào file hoặc chương trình khác.

</details>
