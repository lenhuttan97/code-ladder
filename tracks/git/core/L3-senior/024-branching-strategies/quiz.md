# Quiz: Chiến lược nhánh

Trả lời mà không mở lại bài.

1. Hai câu hỏi nào quyết định quy trình nhánh?
2. Git Flow có những nhánh sống lâu nào? Bản vá gấp phải gộp vào đâu?
3. Quên gộp hotfix về `develop` thì khách gặp gì ở bản sau?
4. Tính năng mất ba tuần. Làm sao vẫn giữ nhánh ngắn?
5. Khách ở bản 1.4, `main` đang làm 2.0. Tách nhánh vá từ đâu? Vì sao không từ `main`?
6. Vì sao mỗi môi trường một nhánh là cách làm không tốt?
7. Nhóm muốn chuyển sang trunk-based. Cần có gì trước?
8. Feature flag để lại quá lâu gây hại gì?

<details><summary>Đáp án gợi ý</summary>

1. Bao lâu phát hành một lần, và phải hỗ trợ mấy phiên bản cùng lúc.
2. `main` và `develop`. Vào cả hai.
3. Lỗi đã sửa quay trở lại.
4. Gộp từng phần nhỏ, giấu sau feature flag.
5. Từ tag `v1.4`. Từ `main` thì khách nhận cả code 2.0 chưa xong.
6. Thứ đã test khác thứ được triển khai; các nhánh lệch nhau. Nên đưa cùng một bản build qua các môi trường.
7. Test tự động nhanh, chạy trước khi gộp.
8. Mỗi cờ thêm một nhánh logic phải hiểu và test; code chết nằm lại.

</details>
