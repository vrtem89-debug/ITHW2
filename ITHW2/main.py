class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def make_sound(self):
        print("The animal creates a sound")

    def info(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def make_sound(self):
        print("Woof-woof!")

    def info(self):
        super().info()
        print(f"Breed: {self.breed}")


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def make_sound(self):
        print("Meow!")

    def info(self):
        super().info()
        print(f"Color: {self.color}")



dog1 = Dog("Buddy", 3, "Labrador")
cat1 = Cat("Milo", 2, "Gray")

dog1.info()
dog1.make_sound()

print()

cat1.info()
cat1.make_sound()

