class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    
    def drive(self):
        print(f"Mašīna {self.brand} brauc!")

car1 = Car("Audi", 2020)
car1.drive()