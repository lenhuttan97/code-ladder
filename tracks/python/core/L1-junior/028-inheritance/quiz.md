# Quiz: Kế thừa và đa hình

1. Kế thừa giải quyết vấn đề gì so với viết hai lớp riêng?
2. Gọi `car.label()`, `Car` không có `label`. Python tìm tiếp ở đâu?
3. Ghi đè là gì? Làm sao dùng lại bản của lớp cha bên trong bản ghi đè?
4. **Đoán output.**
   ```python
   class A:
       def name(self):
           return "A"

       def hello(self):
           return "Chào từ " + self.name()


   class B(A):
       def name(self):
           return "B"


   print(A().hello())
   print(B().hello())
   ```
5. **Đoán output.**
   ```python
   class Base:
       def cost(self):
           return 10


   class Extra(Base):
       def cost(self):
           return super().cost() * 2


   print(Extra().cost())
   print(isinstance(Extra(), Base))
   ```
6. **Tìm lỗi.** `AttributeError: 'Manager' object has no attribute 'name'`:
   ```python
   class Employee:
       def __init__(self, name):
           self.name = name


   class Manager(Employee):
       def __init__(self, name, team):
           self.team = team
   ```
7. "Lớp học kế thừa list học sinh" có hợp lý không? Bạn viết thế nào?
8. Vì sao phương thức ghi đè nên giữ nguyên tham số của lớp cha?
9. Viết lại đoạn có `if kind == "sms" ... elif kind == "email" ...` theo đa hình:
   cần những lớp nào, chỗ gọi còn lại gì?
10. `Motorbike` chỉ có `pass`. Tạo lớp này có ích gì so với dùng thẳng `Vehicle`?

<details>
<summary>Đáp án gợi ý</summary>

1. Phần chung viết một lần ở lớp cha; sửa một chỗ là đủ.
2. Ở lớp cha `Vehicle`, rồi lên tiếp nếu `Vehicle` cũng có lớp cha.
3. Viết phương thức trùng tên trong lớp con. Dùng `super().ten(...)`.
4. `Chào từ A` rồi `Chào từ B`. `self` là đối tượng `B` nên `self.name()` dùng bản
   của `B`. Đáp án sai thường gặp: dòng hai cũng là `Chào từ A`.
5. `20` rồi `True`.
6. `Manager` không gọi `super().__init__(name)` nên `name` chưa được cất.
7. Không: lớp học **có** danh sách học sinh. Dùng `self.students = []`.
8. Để chỗ gọi viết cho lớp cha vẫn chạy với lớp con.
9. `SmsNotification` và `EmailNotification` cùng có `render(message)`; chỗ gọi chỉ
   còn `channel.render(message)`.
10. Code đọc rõ nghĩa hơn, và sau này xe máy có quy tắc riêng thì có sẵn chỗ để
    viết mà không ảnh hưởng xe khác.

</details>
