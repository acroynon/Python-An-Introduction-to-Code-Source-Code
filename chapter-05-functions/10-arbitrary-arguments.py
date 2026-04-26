def myFunc(*args):
    print(args[0]);
    for x in args:
        print(x);

myFunc("John", "Smith", 35, True);