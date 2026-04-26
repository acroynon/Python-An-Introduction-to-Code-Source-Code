a = 35; # Global

def myFunc():
    b = 20; # Function Scope
    def myFunc2():
        c = 15; # Inner Function
    print(c); # Invalid Access

myFunc();