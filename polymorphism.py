# ==================== ACTIVITY 2: POLYMORPHISM CHALLENGE ====================

# Base class
class Animal:
    def move(self):
        pass  # Placeholder for polymorphism

# Dog class
class Dog(Animal):
    def move(self):
        print(f"{type(self).__name__} Running on four legs 🐕")

# Bird class
class Bird(Animal):
    def move(self):
        print("Flying in the sky 🐦")

# Fish class
class Fish(Animal):
    def move(self):
        print("Swimming in water 🐟")

# List of animals
animals = [Dog(), Bird(), Fish()]

# Demonstrate polymorphism
for animal in animals:
    animal.move()  # Each move() behaves differently
