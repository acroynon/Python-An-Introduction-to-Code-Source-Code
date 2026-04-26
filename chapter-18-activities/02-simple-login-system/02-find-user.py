users = [
    ("john", "pass123"),
    ("bob", "password1")
]

username = input("Username: ");
password = input("Password: ");

find = (username, password);

if find in users:
    print("Successful Login");
else:
    print("Failed Login")