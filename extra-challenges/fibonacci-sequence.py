try:
    n = int(input("Enter the number of Fibonacci terms (N): "))

    if n <= 0:
        print("Please enter a number greater than 0.")
    else:
        a, b = 0, 1
        
        print(f"The first {n} numbers of the sequence are:")
        
        for i in range(n):
            print(a, end=" ")
            # Update values: 'a' becomes 'b', and 'b' becomes the sum
            # This happens simultaneously in Python
            a, b = b, a + b
            
except ValueError:
    print("Invalid input. Please enter a whole number.")