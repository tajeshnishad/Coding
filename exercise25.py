from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pyhton_learning.txt')
contents = path.read_text()
print(contents)
print("\n")
lines = contents.splitlines()
pi_string = ''
for line in lines:
    print(line)

print("\n")

# 10-2) Learning C
messege = ("I love your dog")
print(f"User Input - {messege}")
print(f"Replacesd - {messege.replace('dog','cat')}")
print(f"Default - {messege}")

print("\n")

from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pyhton_learning.txt')
comments = path.read_text()
lines = comments.splitlines()
for line in lines:
    print(line.replace('python','C'))

print("\n")

# 10-3) Simpler Code
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pyhton_learning.txt')
commenst = path.read_text()
for line_by in commenst.splitlines():
    print(line_by)