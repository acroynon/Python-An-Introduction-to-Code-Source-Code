reader = open("my file.txt", "r");

try:
    print(reader.readlines());
finally:
    reader.close();