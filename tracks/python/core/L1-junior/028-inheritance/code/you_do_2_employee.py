class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def monthly_pay(self):
        return self.salary


class Salesperson(Employee):
    def __init__(self, name, salary, commission):
        super().__init__(name, salary)
        self.commission = commission

    def monthly_pay(self):
        return super().monthly_pay() + self.commission


print(Salesperson("Lan", 10000000, 2000000).monthly_pay())
