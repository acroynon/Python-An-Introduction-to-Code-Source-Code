class A:
    def a(self):
        print("A");
    def b(self):
        print("AB");

class B:
    def b(self):
        print("B");

class C(A, B):
    def c(self):
        print("C");

obj = C();
obj.a();
obj.b();
obj.c();