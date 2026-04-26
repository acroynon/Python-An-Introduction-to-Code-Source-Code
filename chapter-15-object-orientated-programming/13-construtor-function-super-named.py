class A:
    def __init__(self):
        print("A's Constructor");

class B:
    def __init__(self):
        print("B's Constructor");

class C(A, B):
    def __init__(self):
        print("C's Constructor");
        B.__init__();

obj = C();