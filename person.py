class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"Sveiks, {self.name}, tev ir {self.age} gadi!")

person1 = Person("Alex", 17)