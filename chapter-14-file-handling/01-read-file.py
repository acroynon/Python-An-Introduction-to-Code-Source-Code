reader = open("my file.txt", "r");

try:
    print(reader.read());
finally:
    reader.close();