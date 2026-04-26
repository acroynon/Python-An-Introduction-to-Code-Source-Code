class Dog:
    def __init__(self, name):
        self.name = name;

    def bark(self):
        print(self.name + " Barked");

apollo = Dog("Apollo");
print(apollo.name);
apollo.bark();