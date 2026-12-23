# Quiz: scope và vòng đời

Trả lời mà không mở lại bài.

1. Scope mặc định là gì?
2. Sắp theo thứ tự: `@PostConstruct`, constructor, `@PreDestroy`, tiêm phụ thuộc.
3. `A` cần `B`. Cái nào đóng trước?
4. Vì sao service singleton không nên giữ tên người dùng hiện tại trong trường?
5. `@PreDestroy` trên bean prototype có chạy không?
6. Singleton nhận prototype qua constructor. Gọi hai lần có mấy đối tượng prototype?
7. Sửa câu 6 thế nào?
8. Ném lỗi trong `@PostConstruct` thì sao?

<details><summary>Đáp án gợi ý</summary>

1. `singleton`.
2. constructor, tiêm phụ thuộc, `@PostConstruct`, `@PreDestroy`. Với constructor injection, phụ thuộc đến ngay trong constructor.
3. `A`, vì nó dùng `B`.
4. Mọi luồng dùng chung một đối tượng, dữ liệu lẫn nhau.
5. Không.
6. Một. Sai thường gặp: hai.
7. `ObjectProvider<T>` rồi `getObject()`.
8. Context không khởi động.

</details>
