try:
    print(5/0)
except ZeroDivisionError:
    print("You can't devide by zero")

try:
    print(7/0)
except ZeroDivisionError:
    print("You can't devide by zero error")

try:
    print(9/0)
except ZeroDivisionError:
    print(f"Number cannot be devided by zero")