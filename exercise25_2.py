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
# answer = 0
# while True:
#     num_1 = input("Enter 'q' to Quit\nEnter the 1st number: ")
#     op = input("Enter the Operand for performing operation '+','-','/','*': ")
#     num_2 = input("Enter 'q' to Quit\nEnter the 2nd number: ")
#     try:
#         input_1 = int(num_1)
#         input_2 = int(num_2)
#     except (ValueError,ZeroDivisionError):
#         pass

#     if op == '+':
#         answer = input_1 + input_2

#     elif op == "-":
#         answer = input_1 - input_2

#     elif op == '/':
#         answer = input_1 / input_2

#     elif op == '*':
#         answer = input_1 * input_2

#     elif input_2 or input_1 or op == 'q':
#         break

#     print(answer)

print("\n")

# 10-8) Cats and Dogs 
# from pathlib import Path

# def access_file(path):
#     try:
#         contents = path.read_text(encoding='utf-8')
#     except FileNotFoundError:
#         print(f"File {path} does not exit")

#     else:
#         print(contents)

# cats = Path("/Users/tajeshnishad/VS code/Coding/cats.txt")
# cats.write_text('Siamese\nMaine Coon\nBengal')
# access_file(cats)

# print("\n")

# dogs = Path("/Users/tajeshnishad/VS code/Coding/dogs.txt")
# dogs.write_text("German Sepherd\nLabradog\nBeagle")
# access_file(dogs)

# print("\n")

# path_t = Path("/Users/alice.txt")
# access_file(path_t)


# print("\n")


# 10-9) Silently Cats and Dogs 
from pathlib import Path
def access_file(path):
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass

    else:
        print(contents)

cats = Path("/Users/tajeshnishad/VS code/Coding/billa.txt")
access_file(cats)

print("\n")

dogs = Path("/Users/tajeshnishad/VS code/Coding/dogesh.txt")
access_file(dogs)

print("\n")

# 10-10) Common Words 
from pathlib import Path

def count_number_words(book):
    try:
        spliting_words = book.read_text(encoding='utf-8').lower().split()
        
    except FileNotFoundError:
        print("File not found")
    else:
        word_find = input("Enter the word you want to find: ")
        occourance = spliting_words.count(word_find)
        print(f"Number of times these {word_find} ussed in file is: {occourance}")

book = Path("/Users/tajeshnishad/VS code/Coding/pg42574.txt")
count_number_words(book)

alice = Path("/alice.txt/")
count_number_words(alice)