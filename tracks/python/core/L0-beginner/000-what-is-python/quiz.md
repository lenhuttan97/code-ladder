# Quiz: Python là gì?

1. Python, CPython và trình thông dịch khác nhau thế nào? Dùng hình ảnh công thức nấu
   ăn và đầu bếp để giải thích.
2. Cuối năm 1989, Guido van Rossum gặp khó gì khi dùng C, và khó gì khi dùng shell?
3. Cái tên Python từ đâu ra? Ông muốn một cái tên thế nào?
4. Nối triết lý với cơ chế: "dễ đọc", "mở rộng được", "thư viện chuẩn lớn". Mỗi cái
   Python làm bằng cách nào?
5. Kể các bước từ lúc gõ `python3 hello.py` tới lúc có kết quả. Vì sao nói CPython
   vừa biên dịch vừa thông dịch?
6. File `.pyc` được tạo khi nào? Nó làm chương trình chạy nhanh hơn hay chỉ nạp nhanh
   hơn?
7. Vòng lặp Python chậm. Vậy vì sao huấn luyện AI bằng Python vẫn nhanh?
8. **Tìm chỗ sai.** "Các công ty AI chọn Python vì đó là ngôn ngữ chạy nhanh nhất."
   Sửa lại câu này cho đúng.
9. NumPy và gói Numeric trước nó đã giúp Python đi trước trong AI ra sao?
10. "Đông người dùng lại càng đông": giải thích vòng lặp này bằng ví dụ thư viện AI.
11. Bạn cộng năm triệu số bằng vòng lặp Python, rồi bằng `sum()`. Đoán xem cách nào
    nhanh hơn, và vì sao.
12. Nêu một ưu điểm và một nhược điểm của Python. Vì sao lỗi kiểu thường lộ lúc chạy
    chứ không bị bắt trước?

<details>
<summary>Đáp án gợi ý</summary>

1. Python là ngôn ngữ, tức quy tắc viết công thức. File `.py` là tờ công thức. Trình
   thông dịch là đầu bếp đọc và làm theo. CPython là đầu bếp phổ biến nhất, viết bằng
   C.
2. C thì dài và nặng cho việc quản trị; shell thì khó gọi các hàm hệ thống của Amoeba
   và khó xử lý lỗi.
3. Từ nhóm hài *Monty Python's Flying Circus*. Ông muốn tên ngắn, dễ nhớ và hơi bí
   ẩn. Đáp án sai thường gặp: con rắn.
4. Dễ đọc: cú pháp gần tiếng Anh, thụt lề tạo khối lệnh. Mở rộng được: viết module
   bằng C/C++ rồi gọi từ Python. Thư viện chuẩn lớn: cài xong là có sẵn `json`,
   `math`, `random`, chỉ cần `import`.
5. CPython đọc file, kiểm tra cú pháp, dịch ra bytecode (biên dịch), rồi trình thông
   dịch chạy từng lệnh bytecode (thông dịch). Đáp án sai thường gặp: Python không biên
   dịch gì.
6. Khi một module được import; file nằm trong `__pycache__`. Nó chỉ giúp nạp nhanh
   hơn. File chạy trực tiếp thì được dịch lại mỗi lần.
7. Phần tính nặng nằm trong thư viện C++ và trên GPU. Python chỉ ra lệnh.
8. Python được chọn vì dễ viết, dễ thử, gọi được code C++ và GPU, và có nhiều thư
   viện. Bản thân vòng lặp Python chậm.
9. Bảng số đã có trong Python từ những năm 1990. Khi AI bùng nổ, thư viện mới dựa vào
   cách dùng quen thuộc đó, không phải bắt đầu từ đầu.
10. Nhiều người làm AI dùng Python nên thư viện mới viết cho Python; có nhiều thư viện
    nên người mới lại chọn Python.
11. `sum()` nhanh hơn, vì vòng lặp của nó chạy trong C, còn vòng lặp kia đi qua trình
    thông dịch từng lượt.
12. Ví dụ ưu: dễ đọc, viết nhanh. Ví dụ nhược: vòng lặp tính toán thuần chậm hơn C hay
    Java. Python kiểm tra kiểu lúc lệnh thật sự chạy, nên dòng chưa chạy tới thì chưa
    lộ lỗi.

</details>
