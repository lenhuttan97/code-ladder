title: Đọc và ghi tệp bằng java.nio.file
+ https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html
+ https://dev.java/learn/java-io/

# Mục tiêu

Sau bài này, người học làm được:

1. Đọc, ghi, nối thêm và xóa tệp văn bản bằng `Path` và `Files`.
2. Xử lý tệp lớn từng dòng, không nạp hết vào bộ nhớ.
3. Bảo đảm tệp luôn được đóng bằng try-with-resources.
4. Chọn giữa đọc chữ và đọc byte, và giải thích vai trò của bảng mã.

# Giải thích

Tới giờ dữ liệu mất khi chương trình dừng. Muốn giữ lại thì phải ghi ra tệp. Java có hai bộ công cụ: `java.io.File` từ thời đầu, và `java.nio.file` ra sau. Hãy dùng bộ mới, gồm hai phần:

- **`Path`**: một đường dẫn. Nó chỉ là địa chỉ; tệp có thể chưa tồn tại.
- **`Files`**: các phương thức làm việc với tệp ở địa chỉ đó.

Mọi việc với tệp đều có thể hỏng: không có tệp, không có quyền, hết đĩa. Vì vậy các phương thức này ném `IOException`, là loại checked (bài 023): bạn phải bắt hoặc khai báo `throws`.

## Đọc hết hay đọc từng phần?

| Tệp | Dùng |
|---|---|
| nhỏ (cấu hình, vài nghìn dòng) | `readString`, `readAllLines`, `writeString` |
| lớn hoặc không biết bao lớn | `newBufferedReader`, `Files.lines` |
| không phải chữ (ảnh, zip) | `InputStream`, `OutputStream` |

## Phải đóng

Mở tệp là mượn tài nguyên của hệ điều hành. Không đóng thì dữ liệu có thể chưa được ghi, và chương trình chạy lâu sẽ hết số tệp được mở. **try-with-resources** đóng giúp, kể cả khi có lỗi.

# Ví dụ

Mỗi ví dụ dùng tệp tạm và tự dọn khi xong.

## Ví dụ mẫu (I Do)

### Tệp nhỏ

@@code Demo.java

Kết quả của `Demo.java`:

@@out Demo.java

- `folder.resolve("menu.txt")` nối đường dẫn đúng cách trên mọi hệ điều hành. Đừng tự nối bằng `"/"`.
- Mặc định `Files` dùng bảng mã UTF-8, nên tiếng Việt an toàn.

### Tệp lớn

@@code LargeFile.java

Kết quả của `LargeFile.java`:

@@out LargeFile.java

Mỗi lúc chỉ có một dòng trong bộ nhớ. `Files.lines` cũng giữ tệp mở, nên nó cũng phải nằm trong `try (...)`.

### try-with-resources làm gì

@@code CloseOrder.java

Kết quả của `CloseOrder.java`:

@@out CloseOrder.java

Cái mở sau được đóng trước, và mọi thứ đã đóng **trước khi** `catch` chạy. Lớp nào cài `AutoCloseable` cũng dùng được với cú pháp này.

### Byte và bảng mã

@@code Bytes.java

Kết quả của `Bytes.java`:

@@out Bytes.java

Tệp chỉ chứa byte. **Bảng mã** quy định byte nào là chữ nào. Ghi bằng UTF-8 mà đọc bằng bảng mã khác thì ra chữ lạ. Trong thực tế, chép tệp chỉ cần `Files.copy`; vòng lặp ở đây cho thấy bên trong nó làm gì.

## Cùng làm (We Do): tệp có thể chưa có

Lần chạy đầu tiên chưa có tệp ghi chú, và đó là chuyện bình thường:

```java
static List<String> readNotes(Path file) throws IOException {
    try {
        return Files.____(file);
    } catch (____ error) {
        return ____;
    }
}
```

Gợi ý: nếu bắt `IOException` chung thì "không có quyền đọc" cũng thành "chưa có ghi chú". Chuyện gì xảy ra ở lần lưu tiếp theo?

Đáp án (`WeDo.java`):

@@code WeDo.java

@@out WeDo.java

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `largestFiles(folder, count)`: các tệp lớn nhất trong thư mục và mọi thư mục con. Gợi ý: `Files.walk`.
2. `saveSafely(file, content)`: mất điện giữa chừng cũng không để lại tệp viết dở. Gợi ý: ghi vào tệp tạm **cùng thư mục**, rồi đổi tên.
3. `resolveInside(root, name)`: `name` do người dùng gửi lên. Từ chối `../../etc/passwd`.

@@code YouDo.java

@@out YouDo.java

Bài 3 chặn một lỗ hổng thật tên là *path traversal*. Phải `normalize()` trước rồi mới so `startsWith`. Nếu thư mục có thể chứa liên kết tượng trưng thì cần kiểm tra thêm bằng `toRealPath()`.

# Lỗi hay gặp

@@code Misconceptions.java

Kết quả của `Misconceptions.java`:

@@out Misconceptions.java

1. **`writeString` xóa nội dung cũ.** Muốn thêm vào cuối thì truyền `StandardOpenOption.APPEND`.
2. **Quên đóng.** Tệp có 0 byte, vì dữ liệu còn nằm trong bộ đệm. Dùng try-with-resources.
3. **Thông báo của `NoSuchFileException` chỉ có đường dẫn.** In cả tên lỗi, và nhớ rằng đường dẫn tương đối tính từ **nơi chạy lệnh**, không phải từ nơi đặt file `.java`.
4. **`Files.exists(file)` rồi mới đọc.** Giữa hai lệnh, tệp có thể bị xóa. Cứ đọc và bắt `NoSuchFileException`.
5. **`readAllLines` với tệp vài GB.** `OutOfMemoryError`. Dùng cách đọc từng dòng.

# Tóm tắt

- `Path` là địa chỉ, `Files` là thao tác; nối bằng `resolve`.
- Tệp nhỏ thì đọc hết, tệp lớn thì đọc từng dòng.
- Mọi thứ mở ra đều đặt trong `try (...)`.
- Chữ là byte cộng bảng mã; dùng UTF-8.
- Đường dẫn từ người dùng phải được kiểm tra.

Bài tiếp theo: `037-mini-project-task-manager-file`, ứng dụng quản lý công việc lưu dữ liệu ra tệp.
=====QUIZ
# Quiz: Đọc và ghi tệp

Trả lời mà không mở lại bài.

1. Tạo `Path.of("a.txt")` có tạo ra tệp không?
2. Đếm số dòng của một tệp log 5 GB. Dùng cách nào? Vì sao không dùng `readAllLines`?
3. Viết đoạn thêm một dòng vào **cuối** tệp đã có.
4. try-with-resources bảo đảm điều gì mà `close()` ở cuối phương thức không bảo đảm?
5. Tệp có dữ liệu khi gỡ lỗi nhưng rỗng khi chạy thật. Nghi ngờ đầu tiên?
6. Tệp hiện `trÃ ` thay vì `trà`. Chuyện gì đã xảy ra?
7. `catch (IOException e) { return List.of(); }` khi đọc dữ liệu người dùng nguy hiểm ở đâu?
8. Người dùng tải tệp theo tên họ gửi: `Files.readString(root.resolve(name))`. Lỗ hổng là gì?

<details><summary>Đáp án gợi ý</summary>

1. Không, nó chỉ là địa chỉ.
2. `Files.lines(file)` với `count()`, trong `try (...)`. `readAllLines` nạp cả 5 GB.
3. `Files.writeString(file, "dòng mới\n", StandardOpenOption.APPEND)`.
4. Đóng cả khi có lỗi hoặc `return` giữa chừng, theo đúng thứ tự ngược.
5. Quên đóng (hoặc `flush`) bộ ghi.
6. Ghi bằng UTF-8, đọc bằng bảng mã khác.
7. Lỗi quyền hay lỗi đĩa bị coi là "chưa có dữ liệu", rồi lần lưu sau ghi đè mất dữ liệu thật.
8. `../../` thoát ra ngoài thư mục (path traversal). Chuẩn hóa rồi kiểm tra `startsWith(root)`.

</details>
