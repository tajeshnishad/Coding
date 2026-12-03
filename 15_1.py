from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pi_digit_lines.txt')
print(path.read_text().strip())
lines = path.read_text().splitlines()

pi_tring = ''
for line in lines:
    pi_tring += line

print(pi_tring)

print("\n")

from pathlib import Path 
path = Path('/Users/tajeshnishad/VS code/Coding/pi_digit_lines.txt')
contents = path.read_text()
print(contents)

muli_lines = path.read_text().splitlines()
print(muli_lines)

pi_string = ''

for sigl_lline in muli_lines:
    pi_string += sigl_lline

print(pi_string)

print("\n")

