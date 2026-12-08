print("\nEnter 2 number's for division")
print("Enter 'q' to quit")
answer = 0.00
while True:
    first_n = input("Enter the first number: ")
    if first_n == 'q':
        break

    second_n = input("Enter the Second number: ")
    if second_n == 'q':
        break
    
    try:
        answer = float(first_n)/float(second_n)
    except ZeroDivisionError:
        print("number cannot be devided by zero ! SORRY Champ!!")
    
    else:
        print(f"Answer for given input is : {answer}\n")