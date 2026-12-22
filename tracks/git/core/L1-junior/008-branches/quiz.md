# Quiz: Nhánh

1. Nhánh trong Git thật ra là gì? Vì sao tạo nhánh rất nhanh?
2. `HEAD` là gì?
3. Khi commit trên nhánh `a`, nhãn nào dời đi, nhãn nào đứng yên?
4. Viết lệnh: tạo nhánh `fix-login` từ `main` dù đang ở nhánh khác.
5. Bạn sửa file chưa commit rồi `git switch other`. Khi nào Git cho qua, khi nào từ chối?
6. `git branch -d` và `-D` khác nhau thế nào?
7. **Đoán kết quả.** `main` có file `a.txt`. Trên nhánh `x` bạn thêm và commit `b.txt`. Quay về `main`, `ls` thấy gì? `b.txt` có mất không?
8. **Tìm lỗi.** Nhánh mới tạo có sẵn ba commit lạ của tính năng khác. Vì sao?
9. Bạn lỡ **commit** một lần trên `main`, chưa push. Nêu hai lệnh để chuyển commit đó sang nhánh `add-milk`.
10. `git log main..x` cho biết điều gì?

<details>
<summary>Đáp án gợi ý</summary>

1. Một cái tên trỏ tới một commit; tạo nhánh không chép file.
2. Cho biết đang đứng ở nhánh (hay commit) nào.
3. Nhãn `a` dời sang commit mới; các nhánh khác đứng yên.
4. `git switch -c fix-login main`.
5. Cho qua khi file đang sửa giống nhau ở hai nhánh; từ chối khi chuyển sẽ ghi đè thay đổi.
6. `-d` chỉ xóa nhánh đã gộp; `-D` xóa bất kể.
7. Chỉ `a.txt`. `b.txt` không mất, nó nằm trong commit của nhánh `x`.
8. Nhánh được tạo khi đang đứng ở nhánh tính năng kia, không phải `main`.
9. `git branch add-milk` (dán nhãn vào commit hiện tại), rồi `git reset --hard HEAD~1` trên `main`. Phải chắc không còn thay đổi chưa commit.
10. Các commit có trên `x` mà `main` chưa có.

</details>
