from pathlib import Path

path = Path('/Users/tajeshnishad/VS code/Coding/pi_digit.txt')
conetents = path.read_text()
print(conetents)

print("\n")

with open('pi_digit.txt') as pd:
    print(pd.read())

print("\n")

from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pi_digit.txt')
print(path.read_text())