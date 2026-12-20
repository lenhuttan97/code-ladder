a = [1, 2]
b = a
b.append(3)
print("a sau khi sửa b:", a)
c = a[:]
c.append(4)
print("a sau khi sửa c:", a)
print("c:", c)
