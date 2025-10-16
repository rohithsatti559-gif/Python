class Person:
    def __init__(self, name=None, age=None):
        if name is not None and age is not None:
            print(f"Name: {name}, Age: {age}")
        elif name is not None:
            print(f"Name: {name}")
        else:
            print("No data provided")

# Examples
Person()               # No data provided
Person("Alice")        # Name: Alice
Person("Bob", 25)      # Name: Bob, Age: 25
