a = 35; # Global

def myFunc():
    b = 20; # Function Scope
    a += 10;
    print(a);
    print(b);

myFunc();