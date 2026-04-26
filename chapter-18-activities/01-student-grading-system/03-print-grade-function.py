grade = input("What is the grade?");
grade = int(grade);

def print_grade(letter):
    print("Grade: " + grade);

if grade < 60:
    print_grade("F");
elif grade < 70:
    print_grade("D");
elif grade < 80:
    print_grade("C");
elif grade < 90:
    print_grade("B");
else:
    print_grade("A")