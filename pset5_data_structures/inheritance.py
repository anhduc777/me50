# PSet 5: Inheritance - anhduc777
# Simulate genetic inheritance of a trait

class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.clean = False

    def walk(self):
        print(f"{self.name} walks.")

    def clean(self):
        self.clean = True
        print(f"{self.name} is now clean.")

class Dog(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)

    def bark(self):
        print("Woof!")


class Cat(Animal):
    def __init__(self, name, age):
        super().__init__(name, age)

    def meow(self):
        print("Meow!")


if __name__ == "__main__":
    dog = Dog("Rex", 5)
    cat = Cat("Whiskers", 3)
    dog.bark()
    dog.walk()
    cat.meow()
    cat.walk()
