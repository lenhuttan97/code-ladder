---
title: "Đọc và ghi tệp bằng java.nio.file"
track: java/core
level: L2
prereqs:
  - tracks/java/core/L1-junior/023-exceptions
status: verified
scene3d: null
sources:
  - https://docs.oracle.com/javase/tutorial/essential/io/
  - https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/nio/file/Files.html
  - https://dev.java/learn/java-io/
video:
  youtube: null
  tiktok: null
---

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

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.List;

public class Demo {
    public static void main(String[] args) throws IOException {
        Path folder = Files.createTempDirectory("demo");
        Path file = folder.resolve("menu.txt");

        Files.writeString(file, "trà 30000\n");
        Files.write(file, List.of("bánh 45000", "sữa 25000"), StandardOpenOption.APPEND);

        System.out.println(Files.readAllLines(file));
        System.out.println(file.getFileName() + ", " + Files.size(file) + " byte, tồn tại: " + Files.exists(file));

        Files.delete(file);
        Files.delete(folder);
        System.out.println("tồn tại: " + Files.exists(file));
    }
}
```

Kết quả của `Demo.java`:

```
[trà 30000, bánh 45000, sữa 25000]
menu.txt, 35 byte, tồn tại: true
tồn tại: false
```

- `folder.resolve("menu.txt")` nối đường dẫn đúng cách trên mọi hệ điều hành. Đừng tự nối bằng `"/"`.
- Mặc định `Files` dùng bảng mã UTF-8, nên tiếng Việt an toàn.

### Tệp lớn

```java
import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.stream.Stream;

public class LargeFile {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("log", ".txt");
        try {
            try (BufferedWriter writer = Files.newBufferedWriter(file)) {
                for (int i = 1; i <= 100_000; i++) {
                    writer.write((i % 1000 == 0 ? "ERROR " : "INFO ") + i);
                    writer.newLine();
                }
            }

            int errors = 0;
            try (BufferedReader reader = Files.newBufferedReader(file)) {
                String line;
                while ((line = reader.readLine()) != null) {
                    if (line.startsWith("ERROR")) {
                        errors++;
                    }
                }
            }
            System.out.println("đọc từng dòng: " + errors);

            try (Stream<String> lines = Files.lines(file)) {
                System.out.println("dùng stream:   " + lines.filter(line -> line.startsWith("ERROR")).count());
            }
        } finally {
            Files.delete(file);
        }
    }
}
```

Kết quả của `LargeFile.java`:

```
đọc từng dòng: 100
dùng stream:   100
```

Mỗi lúc chỉ có một dòng trong bộ nhớ. `Files.lines` cũng giữ tệp mở, nên nó cũng phải nằm trong `try (...)`.

### try-with-resources làm gì

```java
public class CloseOrder {
    record Door(String name) implements AutoCloseable {
        Door {
            System.out.println("mở " + name);
        }

        @Override
        public void close() {
            System.out.println("đóng " + name);
        }
    }

    public static void main(String[] args) {
        try (Door outer = new Door("ngoài"); Door inner = new Door("trong")) {
            System.out.println("đang ở giữa " + outer.name() + " và " + inner.name());
            throw new IllegalStateException("có chuyện");
        } catch (IllegalStateException error) {
            System.out.println("bắt sau khi đóng: " + error.getMessage());
        }
    }
}
```

Kết quả của `CloseOrder.java`:

```
mở ngoài
mở trong
đang ở giữa ngoài và trong
đóng trong
đóng ngoài
bắt sau khi đóng: có chuyện
```

Cái mở sau được đóng trước, và mọi thứ đã đóng **trước khi** `catch` chạy. Lớp nào cài `AutoCloseable` cũng dùng được với cú pháp này.

### Byte và bảng mã

```java
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

public class Bytes {
    static long copy(InputStream input, OutputStream output) throws IOException {
        byte[] buffer = new byte[8192];
        long total = 0;
        int count;
        while ((count = input.read(buffer)) != -1) {
            output.write(buffer, 0, count);
            total += count;
        }
        return total;
    }

    public static void main(String[] args) throws IOException {
        Path source = Files.createTempFile("a", ".bin");
        Path target = Files.createTempFile("b", ".bin");
        Files.write(source, new byte[20_000]);
        try (InputStream input = Files.newInputStream(source); OutputStream output = Files.newOutputStream(target)) {
            System.out.println("đã chép " + copy(input, output) + " byte");
        }
        System.out.println("giống nhau: " + (Files.mismatch(source, target) == -1));

        byte[] text = "trà".getBytes(StandardCharsets.UTF_8);
        System.out.println("3 chữ, " + text.length + " byte; đọc sai bảng mã: " + new String(text, StandardCharsets.ISO_8859_1).length() + " ký tự");
        Files.delete(source);
        Files.delete(target);
    }
}
```

Kết quả của `Bytes.java`:

```
đã chép 20000 byte
giống nhau: true
3 chữ, 4 byte; đọc sai bảng mã: 4 ký tự
```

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

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;
import java.util.List;

public class WeDo {
    static List<String> readNotes(Path file) throws IOException {
        try {
            return Files.readAllLines(file);
        } catch (NoSuchFileException error) {
            return List.of();
        }
    }

    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("notes", ".txt");
        Files.writeString(file, "mua trà\nmua bánh\n");
        System.out.println(readNotes(file));
        Files.delete(file);
        System.out.println(readNotes(file));
    }
}
```

```
[mua trà, mua bánh]
[]
```

## Tự làm (You Do)

Lời giải nằm trong `YouDo.java`.

1. `largestFiles(folder, count)`: các tệp lớn nhất trong thư mục và mọi thư mục con. Gợi ý: `Files.walk`.
2. `saveSafely(file, content)`: mất điện giữa chừng cũng không để lại tệp viết dở. Gợi ý: ghi vào tệp tạm **cùng thư mục**, rồi đổi tên.
3. `resolveInside(root, name)`: `name` do người dùng gửi lên. Từ chối `../../etc/passwd`.

```java
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.Comparator;
import java.util.List;
import java.util.stream.Stream;

public class YouDo {
    static List<String> largestFiles(Path folder, int count) throws IOException {
        record Entry(Path path, long size) {}
        try (Stream<Path> paths = Files.walk(folder)) {
            List<Path> files = paths.filter(Files::isRegularFile).toList();
            List<Entry> entries = new java.util.ArrayList<>();
            for (Path file : files) {
                entries.add(new Entry(file, Files.size(file)));
            }
            entries.sort(Comparator.comparingLong(Entry::size).reversed());
            return entries.stream().limit(count).map(entry -> folder.relativize(entry.path()) + " " + entry.size()).toList();
        }
    }

    /** Readers see the old file or the new file, never half of it. */
    static void saveSafely(Path file, String content) throws IOException {
        Path temporary = Files.createTempFile(file.toAbsolutePath().getParent(), "save", ".tmp");
        try {
            Files.writeString(temporary, content);
            Files.move(temporary, file, StandardCopyOption.REPLACE_EXISTING, StandardCopyOption.ATOMIC_MOVE);
        } finally {
            Files.deleteIfExists(temporary);
        }
    }

    static Path resolveInside(Path root, String name) {
        Path base = root.toAbsolutePath().normalize();
        Path target = base.resolve(name).normalize();
        if (!target.startsWith(base)) {
            throw new IllegalArgumentException("ngoài thư mục cho phép: " + name);
        }
        return target;
    }

    public static void main(String[] args) throws IOException {
        Path root = Files.createTempDirectory("root");
        Files.createDirectories(root.resolve("a/b"));
        saveSafely(root.resolve("small.txt"), "x");
        saveSafely(root.resolve("a/b/big.txt"), "x".repeat(50));
        saveSafely(root.resolve("a/b/big.txt"), "y".repeat(40));
        System.out.println(largestFiles(root, 5));
        System.out.println(root.toAbsolutePath().relativize(resolveInside(root, "a/../small.txt")));
        try {
            resolveInside(root, "../../etc/passwd");
        } catch (IllegalArgumentException error) {
            System.out.println(error.getMessage());
        }
        try (Stream<Path> paths = Files.walk(root)) {
            for (Path path : paths.sorted(Comparator.reverseOrder()).toList()) {
                Files.delete(path);
            }
        }
    }
}
```

```
[a/b/big.txt 40, small.txt 1]
small.txt
ngoài thư mục cho phép: ../../etc/passwd
```

Bài 3 chặn một lỗ hổng thật tên là *path traversal*. Phải `normalize()` trước rồi mới so `startsWith`. Nếu thư mục có thể chứa liên kết tượng trưng thì cần kiểm tra thêm bằng `toRealPath()`.

# Lỗi hay gặp

```java
import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;

public class Misconceptions {
    public static void main(String[] args) throws IOException {
        Path file = Files.createTempFile("x", ".txt");
        Files.writeString(file, "dữ liệu quý");
        Files.writeString(file, "mới");
        System.out.println("writeString ghi đè: " + Files.readString(file));

        BufferedWriter writer = Files.newBufferedWriter(file);
        writer.write("chưa đóng");
        System.out.println("quên close: " + Files.size(file) + " byte");
        writer.close();
        System.out.println("sau close:  " + Files.size(file) + " byte");
        Files.delete(file);

        try {
            Files.readString(Path.of("khong-co.txt"));
        } catch (NoSuchFileException error) {
            System.out.println("NoSuchFileException: " + error.getMessage());
        }
    }
}
```

Kết quả của `Misconceptions.java`:

```
writeString ghi đè: mới
quên close: 0 byte
sau close:  12 byte
NoSuchFileException: khong-co.txt
```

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
