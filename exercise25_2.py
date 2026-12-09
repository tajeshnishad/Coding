# # 10-6 Addition
# input_1 = input("Enter the 1st number for addittion: ")
# input_2 = input("Enter the 2nd number for addittion: ")

# try:
#     num_1 = int(input_1)
#     num_2 = int(input_2)
# except ValueError:
#     print(f"\nPlease try entering number.\nNumber and alphabet can't be added.\nThankyou")

# else:
#     answer = num_1 + num_2
#     print(answer)

# print("\n")

# 10-7 Addition Calculator
answer = 0
while True:
    num_1 = input("Enter 'q' to Quit\nEnter the 1st number: ")
    op = input("Enter the Operand for performing operation '+','-','/','*': ")
    num_2 = input("Enter 'q' to Quit\nEnter the 2nd number: ")
    try:
        input_1 = int(num_1)
        input_2 = int(num_2)
    except ValueError and ZeroDivisionError:
        pass

    if op == '+':
        answer = input_1 + input_2

    elif op == "-":
        answer = input_1 - input_2

    elif op == '/':
        answer = input_1 / input_2

    elif op == '*':
        answer = input_1 * input_2

    elif input_2 or input_1 or op == 'q':
        break

    print(answer)
