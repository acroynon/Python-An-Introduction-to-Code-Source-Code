reader = open("my file.txt", "w");

try:
    print(reader.write("Something Else"));
finally:
    reader.close();