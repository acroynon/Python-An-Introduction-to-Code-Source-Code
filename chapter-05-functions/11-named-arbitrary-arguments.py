def myFunc(**args):
    print(args["fname"]);
    print(args["lname"]);

myFunc(fname = "John", lname = "Smith");