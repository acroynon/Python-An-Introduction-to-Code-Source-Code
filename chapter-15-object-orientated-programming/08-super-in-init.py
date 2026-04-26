class Person:
    def __init__(self, name):
        self.name = name;

    def print_name(self):
        print(self.name);

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name);
        self.student_id = student_id;

    def print_student_id(self):
        print(self.student_id);

    def print_name(self):
        super().print_name();
        print(self.student_id);

john = Student("John", "123");
john.print_name();