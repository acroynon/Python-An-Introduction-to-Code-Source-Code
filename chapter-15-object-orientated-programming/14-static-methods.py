class Dog:
    def __init__(self, name):
        self.name = name;

    @staticmethod
    def bark():
        print("Bark");

Dog.bark();