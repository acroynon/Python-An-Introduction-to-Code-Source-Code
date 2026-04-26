class Dog:
    name = "Fido";

    def bark(self):
        print(self.name + " Barked");

fido = Dog();
print(fido.name);
fido.bark();

daisy = Dog();
daisy.name = "Daisy";
print(daisy.name);
daisy.bark();