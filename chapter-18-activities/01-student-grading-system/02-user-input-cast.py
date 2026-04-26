grade = input("What is the grade?");
grade = int(grade);

if grade < 60:
    print("Grade: F");
elif grade < 70:
    print("Grade: D");
elif grade < 80:
    print("Grade: C");
elif grade < 90:
    print("Grade: B");
else:
    print("Grade: A")