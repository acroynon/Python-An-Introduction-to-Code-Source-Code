reader = open("my file.txt", "w");

try:
    print(reader.write("More Text"));
finally:
    reader.close();