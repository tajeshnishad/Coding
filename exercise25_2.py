input_1 = input("Enter the 1st number for addittion: ")
input_2 = input("Enter the 2nd number for addittion: ")

try:
    num_1 = int(input_1)
    num_2 = int(input_2)
except ValueError:
    print(f"\nPlease try entering number.\nNumber and alphabet can't be added.\nThankyou")

else:
    answer = num_1 + num_2
    print(answer)

print("\n")