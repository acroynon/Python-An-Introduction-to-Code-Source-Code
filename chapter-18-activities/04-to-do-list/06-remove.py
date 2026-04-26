list = ["Do laundry", "Cut Grass"];

def print_list():
    for index in range(len(list)):
        print("[{}] {}".format(index, list[index]));

print_list();

while True:
    operation = input("[V]iew list, [A]dd to list, [R]emove from list, [E]xit:");
    operation = operation.lower();

    if operation == "v":
        print_list();
    elif operation == "a":
        new_item = input("Enter new item: ");
        list.append(new_item);
    elif operation == "r":
        index = input("Enter index: ");
        index = int(index);
        del list[index];
    elif operation == "e":
        print("Exit");