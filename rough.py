numbers = ['85.5', '90']
sum = 0
for number in numbers:
    print(type(number))
    value = float(number)
    print(type(value))
    sum += value
    print(sum)