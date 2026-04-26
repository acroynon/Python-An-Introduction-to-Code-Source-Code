a = {
    "first_name": "John",
    "last_name": "Smith",
    "age": 42
}

def store(data):
    writer = open("store", "wt");
    for key in data.keys():
        writer.write(key + "=" + str(data[key]) + "\n");
    writer.close();