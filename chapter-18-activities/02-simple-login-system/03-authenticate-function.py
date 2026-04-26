users = [
    ("john", "pass123"),
    ("bob", "password1")
]

def authenticate(pair):
    return pair in users;

username = input("Username: ");
password = input("Password: ");

pair = (username, password);
authenticated = authenticate(pair);

if authenticated:
    print("Successful Login");
else:
    print("Failed Login")