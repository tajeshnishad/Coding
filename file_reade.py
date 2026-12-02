with open('pi_digit.txt') as file_objects:
    contents = file_objects.read()
    print(contents)

print("\n")

with open('pi_digit.txt') as pi_digit:
    print(pi_digit.read())

with open('rough.txt') as rough:
    print(rough.read())

with open('pi_digit.txt') as pd:
    print(pd.read())