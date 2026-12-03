# Is your birthday contained in Pi
with open('pi_million.txt') as content:
    print(content.read())

    print("\n")

from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/Pi_million.txt')
content = path.read_text()
print(f"{content}- Content")
lines = content.splitlines()
print(f"{lines} - lines")
pi_string = ''
for line in lines:
    pi_string += line

birthday = input(f"Enter your Bithday, in the format ddmmyy: ")
if birthday in pi_string:
    print(f"Your birthday appears in hte first million digits of pi!")

else:
    print(f"Your birthday is not in the first million digits of pi!")