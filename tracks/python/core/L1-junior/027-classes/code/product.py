class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.price = price
        self.stock = stock

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("số lượng nhập phải lớn hơn 0")
        self.stock = self.stock + quantity

    def sell(self, quantity):
        if quantity > self.stock:
            raise ValueError(f"chỉ còn {self.stock} {self.name}")
        self.stock = self.stock - quantity
        return self.price * quantity

    def __str__(self):
        return f"{self.name}: còn {self.stock}"


pen = Product("bút", 5000, stock=10)
notebook = Product("vở", 12000)
notebook.restock(3)

print("Thu:", pen.sell(4))
try:
    notebook.sell(5)
except ValueError as error:
    print("Không bán được:", error)
print(pen)
print(notebook)
