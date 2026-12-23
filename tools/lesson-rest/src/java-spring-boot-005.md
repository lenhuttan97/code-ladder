title: "Mini-project: REST API cơ bản"
+ https://docs.spring.io/spring-boot/reference/using/build-systems.html  # starter
+ https://docs.spring.io/spring-boot/reference/features/external-config.html  # application.yaml, profile, @ConfigurationProperties

# Mục tiêu

Sau bài này, người học làm được:

1. Ghép starter, cấu hình, profile và REST thành một dịch vụ mượn sách.
2. Đặt luật nghiệp vụ trong service, mã trạng thái trong controller.
3. Dùng profile để nạp dữ liệu mẫu.
4. Nhận ra lỗi tranh chấp khi nhiều request cùng lúc.

# Giải thích

Bốn bài trước đủ cho một API nhỏ. Điểm mới duy nhất là **chia việc giữa hai lớp**:

```text
LibraryController   đọc request, chọn mã trạng thái
Library (service)   giữ luật, trả một kết quả có tên
```

Service không biết HTTP. Nó trả `LENT`, `NO_SUCH_BOOK`, `ALREADY_LENT`, `LIMIT_REACHED`; controller đổi mỗi giá trị thành một mã.

| Việc | Đường dẫn | Mã |
|---|---|---|
| xem sách | `GET /books` | 200 |
| thêm sách | `POST /books` | 201 |
| mượn | `POST /loans` | 201, 404, 409 |
| trả | `DELETE /loans/{id}` | 204, 404 |

409 (*Conflict*) nghĩa là yêu cầu hợp lệ nhưng trạng thái hiện tại không cho phép.

# Ví dụ

Chạy `bash code/run.sh`.

## Ví dụ mẫu (I Do): thư viện nhỏ

Cấu hình: cổng, giới hạn mượn, và dữ liệu mẫu chỉ ở profile `demo-data`.

@@code demo/resources/application.yaml

@@code demo/LibraryProperties.java

@@code demo/Application.java

Dữ liệu và luật:

@@code demo/Book.java

@@code demo/Library.java

`synchronized` làm cho "kiểm tra rồi ghi" thành một bước, vì service là một đối tượng cho mọi luồng.

@@code demo/LibraryController.java

`switch` không có `default`: thêm một kết quả mới mà quên xử lý thì trình biên dịch báo.

@@code demo/Main.java

@@out demo.txt

`Http.java` là phần gọi endpoint như ở bài 004. Đi theo từng dòng: mượn được; người thứ hai mượn cùng cuốn bị `ALREADY_LENT`; người thứ nhất đủ hai cuốn thì cuốn thứ ba bị `LIMIT_REACHED`; trả xong, sách trống lại.

## Cùng làm (We Do): thêm kết quả `NOT_YOURS`

Chỉ người mượn mới được trả. Điền:

```java
enum Result { LENT, NO_SUCH_BOOK, ALREADY_LENT, LIMIT_REACHED, ____ }

HttpStatus status = switch (result) {
    ...
    case NOT_YOURS -> HttpStatus.____;
};
```

Gợi ý: người gọi được nhận diện nhưng không có quyền với cuốn này.

Đáp án: `NOT_YOURS`, `FORBIDDEN`. Việc biết người gọi là ai cần xác thực, học sau.

## Tự làm (You Do)

1. Đếm số sách mỗi người đang mượn (`youDo1/`).
2. `GET /search?q=&limit=` với `limit` bị kẹp trong 1–50 (`youDo2/`).
3. Từ chối tựa rỗng bằng 400 (`youDo3/`). Bài 006 làm việc này bằng `@Valid`.

@@out youDo1.txt

@@out youDo2.txt

@@out youDo3.txt

# Lỗi hay gặp

**Kiểm tra rồi mới ghi, không khóa** (`misconceptionRace/Main.java`): hai luồng cùng thấy sách còn trống. Chương trình dùng `CyclicBarrier` để ép đúng thời điểm xấu đó, nên lần chạy nào cũng ra.

@@code misconceptionRace/Main.java

@@out misconceptionRace.txt

Một cuốn sách, hai người mượn. Chỉ khóa lúc ghi là chưa đủ; kiểm tra và ghi phải nằm chung một khóa. Với database, đó là việc của giao dịch và ràng buộc.

**Cấu hình sai** (`brokenSeed/`):

@@out brokenSeed.txt

Ba hiểu sai nữa: giữ dữ liệu trong `HashMap` và tưởng nó còn sau khi khởi động lại; để luật mượn trong controller nên không test được nếu thiếu HTTP; trả 200 kèm chữ "lỗi" thay vì mã trạng thái.

# Tóm tắt

- Controller lo HTTP, service lo luật.
- Kết quả có tên (enum) đổi thành mã trạng thái ở một chỗ.
- Profile nạp dữ liệu mẫu, `@ConfigurationProperties` giữ giới hạn.
- Kiểm tra và ghi phải cùng một khóa.

Bài tiếp theo: `006-spring-boot-validation`, xác thực đầu vào và lỗi theo chuẩn.
=====QUIZ
# Quiz: mini-project REST

Trả lời mà không mở lại bài.

1. Việc nào thuộc controller, việc nào thuộc service?
2. Mượn sách đang có người mượn trả mã nào?
3. Vì sao service trả enum thay vì mã HTTP?
4. `switch` trên enum không có `default` lợi gì?
5. Vì sao cần `synchronized` ở `lend`?
6. Chỉ `synchronized` phần ghi có đủ không? Vì sao?
7. Dữ liệu mẫu chỉ có khi nào?
8. Khởi động lại thì sách đang mượn ra sao?

<details><summary>Đáp án gợi ý</summary>

1. HTTP ở controller; luật ở service.
2. 409.
3. Service dùng được không cần web, mã trạng thái quyết ở một chỗ.
4. Thiếu nhánh thì không biên dịch.
5. Nhiều luồng dùng chung một service.
6. Không; hai luồng cùng qua bước kiểm trước khi ai ghi. Sai thường gặp: đủ.
7. Khi profile `demo-data` bật.
8. Mất hết vì chỉ ở trong bộ nhớ.

</details>
