class A:
    static_attribute = "static attribute";
    def __init__(self):
        self.instance_attribute = "instance attribute";
    def some_method(self):
        print("Do Something");

one = A();
one.static_attribute = "Value One";

two = A();
two.static_attribute = "Value Two";

print(one.static_attribute);
print(two.static_attribute);
print(A.static_attribute);