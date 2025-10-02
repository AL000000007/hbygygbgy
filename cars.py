class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

cars = [
    Car("Volvo", 2022),
    Car("Tesla", 2023),
    Car("Toyota", 2021)
]

for car in cars:
    print(car.brand)