class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

car1 = Car("Audi", 2020)
car2 = Car("BMW", 2018)

print(f"{car1.brand} - {car1.year}")
print(f"{car2.brand} - {car2.year}")