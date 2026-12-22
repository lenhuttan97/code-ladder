# Quiz: Mảng

1. Mảng là gì? Chỉ số bắt đầu từ mấy?
2. Khai báo mảng `int[] numbers = {10, 20, 30, 40, 50};`. `numbers[0]` là giá trị nào? `numbers[4]` là giá trị nào?
3. `numbers[5]` với mảng trên sẽ ra sao? Thông báo lỗi là gì?
4. Cho `int[] numbers = {5, 10, 15};`. Duyệt mảng bằng `for-each`, in từng phần tử. Viết code.
5. `Arrays.sort` sắp xếp mảng ở đâu (tại chỗ hay trả về mảng mới)?
6. `Arrays.copyOf` làm gì?
7. Dự đoán output:
   ```java
   int[] a = {3, 1, 2};
   Arrays.sort(a);
   System.out.println(Arrays.toString(a));
   ```
8. Tìm lỗi:
   ```java
   int[] numbers;
   System.out.println(numbers[0]);
   ```
   Thông báo lỗi thực là gì, sửa như thế nào?

<details>
<summary>Đáp án gợi ý</summary>

1. Mảng lưu nhiều giá trị cùng kiểu trong một biến; chỉ số bắt đầu từ 0.
2. `10`, rồi `50`.
3. Ngoài phạm vi → `java.lang.ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5`.
4. `for (int x : numbers) { System.out.println(x); }`.
5. Sắp xếp tại chỗ (trả về `void`, không trả về mảng mới).
6. Tạo một bản sao của mảng (mảng mới cùng giá trị).
7. `[1, 2, 3]`.
8. `error: variable numbers might not have been initialized`. `numbers` chưa được khởi tạo. Sửa: `int[] numbers = {1, 2, 3};`.

</details>
