import random;

fruits = ["Apple", "Banana", "Cherry"];

selection = random.choices(fruits, weight=[5, 1, 1], k=5);

print(selection);