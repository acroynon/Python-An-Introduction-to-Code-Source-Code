try:
    a = int("Hello");
except (ValueError, RuntimeError):
    print("Value Error occured");