# Quiz: ArrayList

1. `ArrayList` hơn mảng ở điểm nào? Khi nào mảng vẫn hợp?
2. Vì sao `List<int>` không biên dịch được? Viết đúng.
3. Nêu lệnh tương ứng của `a[2]`, `a[2] = x`, `a.length`.
4. **Đoán output.**
   ```java
   List<String> list = new ArrayList<>(List.of("a", "b", "c"));
   list.remove(0);
   list.add(1, "x");
   System.out.println(list);
   ```
5. **Đoán output.**
   ```java
   List<Integer> a = new ArrayList<>(List.of(1, 2));
   List<Integer> b = a;
   b.add(3);
   System.out.println(a.size());
   ```
6. `numbers.remove(3)` với `List<Integer>` xóa cái gì? Muốn xóa số 3 thì viết sao?
7. **Tìm lỗi.** Vì sao có `ConcurrentModificationException`? Viết lại bằng một dòng.
   ```java
   for (Integer n : numbers) {
       if (n < 0) numbers.remove(n);
   }
   ```
8. **Tìm lỗi.** `for (int i = 0; i <= list.size(); i++) System.out.println(list.get(i));`
9. Chèn 100000 phần tử vào đầu danh sách chậm hơn hẳn thêm vào cuối. Vì sao?
10. Xếp `List<Student>` theo tên tăng dần: viết câu lệnh.

<details>
<summary>Đáp án gợi ý</summary>

1. Tự dài ra và có sẵn thao tác thêm, xóa, tìm. Mảng hợp khi số phần tử cố định hoặc cần kiểu nguyên thủy gọn nhẹ.
2. Trong `< >` phải là lớp: `List<Integer>`.
3. `list.get(2)`, `list.set(2, x)`, `list.size()`.
4. `[b, x, c]`.
5. `3`. Hai biến cùng trỏ một danh sách.
6. Phần tử ở **vị trí** 3. `numbers.remove(Integer.valueOf(3))`.
7. Danh sách bị sửa khi đang duyệt. `numbers.removeIf(n -> n < 0);`
8. `<=` đi quá một vị trí nên báo `IndexOutOfBoundsException`. Dùng `<`.
9. Mỗi lần chèn đầu phải dời mọi phần tử phía sau; thêm cuối thì không.
10. `students.sort(Comparator.comparing(Student::getName));`

</details>
