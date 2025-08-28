
# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")
    
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Child class with inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # Call parent constructor
        self.gpu = gpu
    
    # Polymorphism: overriding info()
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, GPU: {self.gpu}")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S24", 256)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")

phone1.info()
phone1.call("123456789")

phone2.info()
phone2.call("987654321")

# Activity 2: Polymorphism Challenge

class Animal:
    def move(self):
        print("Animals can move in different ways.")

class Dog(Animal):
    def move(self):
        print("Dog is running")

class Bird(Animal):
    def move(self):
        print("Bird is flying")

class Fish(Animal):
    def move(self):
        print("Fish is swimming")

# Example usage
animals = [Dog(), Bird(), Fish()]

for a in animals:
    a.move()
