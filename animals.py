class Animal:
    def make_sound(self):
        pass

class Dog(Animal):
    def make_sound(self):
        print("Vau vau!")

dog = Dog()
dog.make_sound()