tuple_one = ("One", "Two", "Three");

list_one = list(tuple_one);

list_one[0] = "Zero";
list_one.append("Four");

tuple_one = tuple(list_one);

print(tuple_one);