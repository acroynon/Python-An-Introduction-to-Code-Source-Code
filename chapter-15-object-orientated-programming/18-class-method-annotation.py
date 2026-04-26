class Coffee:
    def __init__(self, milk, num_sugars):
        self.milk = milk;
        self.num_sugars = num_sugars;

    def print_coffee(self):
        print("Milk: " + str(self.milk));
        print("Number Sugars: " + str(self.num_sugars));

    @classmethod
    def milky_coffee(cls):
        return cls(True, 0);

order = Coffee.milky_coffee();
order.print_coffee();