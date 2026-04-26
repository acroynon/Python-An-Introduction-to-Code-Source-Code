list = ["Do laundry", "Cut Grass"];

def print_list():
    for index in range(len(list)):
        print("[{}] {}".format(index, list[index]));

print_list();