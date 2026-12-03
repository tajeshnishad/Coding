from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pyhton_learning.txt')
contents = path.read_text()
print(contents)
print("\n")
lines = contents.splitlines()
pi_string = ''
for line in lines:
    print(line)