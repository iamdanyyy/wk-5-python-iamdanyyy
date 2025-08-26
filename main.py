# Assignment 1
#
#
#

# Base class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")
    
    def charge(self, amount):
        self.battery += amount
        print(f"{self.brand} {self.model} charged. Battery: {self.battery} mAh")

# Child class (Inheritance)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system
    
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling!")

# Create objects
phone1 = Smartphone("Samsung", "S24 Ultra", 512, 5000)
phone2 = GamingSmartphone("Asus", "ROG 7", 1024, 6000, "liquid")

# Demonstration
phone1.make_call("0712345678")
phone2.play_game("PUBG Mobile")
phone2.charge(500)

# Assignment 2
#
#
#

class Animal:
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print("Walking")

class Bird(Animal):
    def move(self):
        print("Flying")

class Fish(Animal):
    def move(self):
        print("Swimming")

dog = Dog()
bird = Bird()
fish = Fish()

dog.move()
bird.move()
fish.move()