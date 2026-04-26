import re;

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

def read():
    reader = open("store", "rt");
    lines = reader.readlines();
    reader.close();
    data = {};
    for line in lines:
        split = re.split("=", line);
        data[split[0]] = split[1].strip();
    return data;

store(a);
b = read();
print(b);