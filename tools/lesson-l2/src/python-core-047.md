title: Đóng gói và phát hành package Python
+ https://packaging.python.org/en/latest/guides/using-testpypi/
+ https://docs.pypi.org/trusted-publishers/
+ https://packaging.python.org/en/latest/specifications/version-specifiers/

# Mục tiêu

Sau bài này, người học làm được:

1. Build ra wheel và sdist, và nói được mỗi loại để làm gì.
2. Kiểm tra gói trước khi phát hành: xem bên trong, cài vào môi trường sạch, chạy thử.
3. Đẩy lên TestPyPI và cài thử từ đó.
4. Nêu các bước lên PyPI thật, và những điều không thể làm lại.

# Giải thích

Bài 045 có một dự án chạy tốt trên máy bạn. Muốn người khác gõ `pip install` là có, bạn cần đóng nó thành một file và đặt lên kho chung.

## Hai loại file

| | Wheel (`.whl`) | Sdist (`.tar.gz`) |
|---|---|---|
| Bên trong | những gì sẽ được cài | mã nguồn đầy đủ |
| Khi cài | chép vào là xong, nhanh | phải build trước |
| Dùng khi | gần như luôn luôn | không có wheel phù hợp, hoặc cần xem nguồn |

Nên phát hành cả hai. Wheel thực chất là một file zip.

## PyPI và TestPyPI

**PyPI** (https://pypi.org) là kho mà `pip` và `uv` tải về. **TestPyPI** (https://test.pypi.org) là bản sao để tập, tài khoản riêng, dữ liệu có thể bị xóa bất kỳ lúc nào.

## Phát hành là việc một chiều

- Tên và số phiên bản đã dùng thì **không dùng lại được**, kể cả khi bạn xóa file đi.
- Người khác có thể tải về trong vòng vài giây.
- Một khóa API lọt vào gói là coi như đã lộ.

Vì vậy phần lớn bài này nói về **kiểm tra trước**.

# Ví dụ

## Ví dụ mẫu (I Do)

`pyproject.toml` của dự án trong `code/project/` có thêm thông tin cho người dùng:

@@code project/pyproject.toml

`readme` thành trang giới thiệu trên PyPI. `license` dùng mã chuẩn SPDX như `MIT`; thiếu giấy phép thì theo luật, người khác không có quyền dùng code của bạn.

### Build, xem, cài thử

`demo.sh`:

@@out demo.sh

Ba bước kiểm tra đáng làm mỗi lần:

1. **Nhìn vào bên trong.** Đủ file chưa? Có gì không nên có, như `.env` hay dữ liệu test?
2. **`twine check`**: README có hiển thị được trên PyPI không.
3. **Cài vào môi trường mới** và chạy **từ thư mục khác**. Đây là bước quan trọng nhất.

### Vì sao phải thử ở môi trường sạch?

`missing_file.sh` cấu hình sai, khiến `cli.py` bị quên khi đóng gói. Trên máy bạn mọi thứ vẫn chạy, còn người dùng nhận được:

@@out missing_file.sh

## Đẩy lên TestPyPI

Bài này không tự chạy bước đẩy, vì nó tạo ra dữ liệu công khai dưới tài khoản của bạn. Các bước:

1. Tạo tài khoản ở https://test.pypi.org, bật xác thực hai lớp.
2. Đổi `name` thành một tên chưa ai dùng, ví dụ thêm tên của bạn: `wordcount-demo-lan`.
3. Tạo **API token** trong phần cài đặt tài khoản.
4. Đẩy lên. `twine` hỏi token; dán vào, đừng ghi nó vào file trong dự án:

```bash
python -m build
twine upload --repository testpypi dist/*
```

5. Cài thử:

```bash
pip install --index-url https://test.pypi.org/simple/ wordcount-demo-lan
```

Nếu gói của bạn cần thư viện khác, có thể chúng không có trên TestPyPI. Cài các thư viện đó từ PyPI trước, rồi thêm `--no-deps` vào lệnh trên.

## Lên PyPI thật

Giống hệt, bỏ `--repository testpypi`. Nhưng cách nên dùng là để **GitHub Actions** làm: khai báo repo của bạn là *trusted publisher* trên PyPI, và workflow chạy khi có tag mới (`git/core#021`, `#022`). Không có token nào để lộ, và bản phát hành luôn được build từ code trong Git.

## Cùng làm (We Do): danh sách kiểm tra

Xếp các bước theo đúng thứ tự: (a) `twine upload`; (b) tăng `version`; (c) cài wheel vào môi trường mới và chạy thử; (d) chạy test; (e) xóa thư mục `dist/` cũ rồi build; (f) gắn tag Git.

Gợi ý: nếu `dist/` còn file của phiên bản cũ thì `dist/*` gồm những gì?

Đáp án: d, b, e, c, f, a.

## Tự làm (You Do)

1. Build `project/`, giải nén file wheel, và tìm nơi ghi lệnh `wordcount`.
2. `stopwords.txt` nằm trong gói. Dùng `importlib.resources` để đọc nó thay vì mở bằng đường dẫn tương đối. Vì sao đường dẫn tương đối sẽ hỏng?
3. Sắp các phiên bản: `0.10.0`, `0.9.0`, `1.0.0`, `1.0.0rc1`. Kiểm tra bằng `version_sort.py`.
4. Đẩy một gói thật lên TestPyPI theo các bước trên, rồi cài từ một máy khác.

Đáp án bài 1: file `entry_points.txt` trong thư mục `.dist-info`. Bài 2: đường dẫn tương đối tính từ nơi người dùng **đứng**, không phải từ nơi gói được cài. Bài 3:

@@out version_sort.py

So như chữ thì `0.10.0` đứng trước `0.9.0`. `rc1` là bản ứng viên, nên đứng trước bản chính thức.

# Lỗi hay gặp

1. **Chỉ thử trong thư mục dự án.** Python nhặt code từ thư mục hiện tại, nên gói thiếu file mà bạn không biết.
2. **Đẩy lại cùng số phiên bản.** PyPI trả về lỗi 400, `File already exists`. Tăng số rồi build lại.
3. **Để token trong `.pypirc` hay trong repo.** Dùng trusted publishing, hoặc trình quản lý mật khẩu của hệ điều hành.
4. **Phát hiện bản lỗi sau khi phát hành.** Dùng **yank** trên PyPI: người mới không nhận bản đó nữa, còn ai đã ghim nó thì vẫn cài được. Rồi phát hành bản vá.
5. **Đặt tên gần giống gói nổi tiếng**, hoặc gõ nhầm tên khi cài. Kẻ xấu lợi dụng đúng điều đó (*typosquatting*). Kiểm tra kỹ tên trước khi `pip install`.

# Tóm tắt

- Build ra wheel để cài và sdist để có mã nguồn.
- Trước khi đẩy: xem bên trong, `twine check`, cài ở môi trường sạch.
- Tập trên TestPyPI trước.
- Số phiên bản không dùng lại được; sai thì yank và ra bản vá.
- Để CI phát hành bằng trusted publishing, không dùng token.

Bài tiếp theo: `048-poetry-vs-uv`, hai công cụ quản lý dự án và cách chọn.
=====QUIZ
# Quiz: Đóng gói và phát hành

Trả lời mà không mở lại bài.

1. Wheel và sdist khác nhau thế nào? `pip` ưu tiên loại nào?
2. Vì sao phải cài thử ở môi trường mới, và từ thư mục khác?
3. Kể ba thứ không nên có trong một gói phát hành.
4. Bạn đẩy `1.2.0`, phát hiện lỗi, xóa đi, sửa, rồi đẩy lại `1.2.0`. Kết quả?
5. Yank khác xóa ở điểm nào?
6. TestPyPI dùng để làm gì? Vì sao cài từ đó đôi khi không tìm thấy thư viện phụ thuộc?
7. Trusted publishing an toàn hơn token ở chỗ nào?
8. Gói đọc `open("stopwords.txt")` chạy tốt trên máy bạn nhưng lỗi trên máy người dùng. Vì sao?

<details><summary>Đáp án gợi ý</summary>

1. Wheel chép vào là xong; sdist phải build. `pip` ưu tiên wheel.
2. Để phát hiện file bị quên; thư mục dự án che mất lỗi này.
3. Khóa bí mật và `.env`; dữ liệu cá nhân; file sinh ra hoặc dữ liệu test nặng.
4. Bị từ chối: phiên bản đã dùng không dùng lại được.
5. Bản bị yank vẫn cài được khi ghim đúng số đó, nên không làm hỏng dự án của người khác.
6. Để tập. Nó không có mọi gói của PyPI.
7. Không có bí mật dài hạn nào để lộ; chỉ workflow của đúng repo mới phát hành được.
8. Đường dẫn tương đối tính từ thư mục người dùng đang đứng. Dùng `importlib.resources`.

</details>
