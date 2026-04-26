a = 35; # Global

def myFunc():
    global a
    b = 20; # Function Scope
    a += 10;
    print(a);
    print(b);

myFunc();