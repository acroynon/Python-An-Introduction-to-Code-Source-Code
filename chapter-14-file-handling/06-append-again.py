reader = open("my file.txt", "a");

try:
    print(reader.write("\nThis is on a new line"));
finally:
    reader.close();