reader = open("my file.txt", "a");

try:
    print(reader.write("More Text"));
finally:
    reader.close();