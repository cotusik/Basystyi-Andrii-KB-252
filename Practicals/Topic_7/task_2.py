class p53:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def __str__(self):
        return f"Car: {self.brand}, Year: {self.year}"


car1 = p53("Toyota", 2020)
car2 = p53("BMW", 2023)

print(car1)
print(car2)