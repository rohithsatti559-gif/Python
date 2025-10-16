# Base class
class Animal:
    def speak(self):
        raise NotImplementedError("Subclass must implement this method")

# Derived classes
class Dog(Animal):
    def speak(self):
        return "Woof! Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class Cow(Animal):
    def speak(self):
        return "Moo!"

# Function to demonstrate polymorphism
def animal_sound(animal):
    print(animal.speak())

# Create objects of different classes
dog = Dog()
cat = Cat()
cow = Cow()

# Call the same method for different objects
animal_sound(dog)  # Woof! Woof!
animal_sound(cat)  # Meow!
animal_sound(cow)  # Moo!
