class Fruit:
    def __init__(self):
        self.fruits = {
            "apple": 0,
            "banana": 1,
            "cherry": 2
        }
    def __getitem__(self, item):
        print("get item: " + item);
        return self.fruits[item];

my_fruit = Fruit();
print(my_fruit["apple"]);