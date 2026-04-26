import os;

exists = os.path.exists("my file.txt");
print("Exists: " + str(exists));

os.remove("my file.txt");

still_exists = os.path.exists("my file.txt");
print("Still Exists: " + str(still_exists));