a = 35; # Global
print(a);

def myFunc():
    b = 20; # Function Scope
    print(a);
    print(b);
    def myFunc2():
        c = 15; # Inner Function
        print(a);
        print(b);
        print(c);
    myFunc2();

myFunc();