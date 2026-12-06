# 1) File Reading and strip
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/favourite_languages.txt')
comments = path.read_text()
lines = comments.splitlines()
number = 0 
for line in lines:
    number += 1
    print(f"{number}: {line.strip()}")

print("\n")

# 2) Word Counter
from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/python_learning.txt")
content = path.read_text()
lines_multi = content.split()
print(f"Total Words in files: {len(lines_multi)}")

print("\n")

# 3) Selective Line Filtering
from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/python_learning.txt")
contents = path.read_text()
lines = contents.splitlines()
for line in lines:
    # print(line)
    if 'loop' in line.lower():
        print(line.replace('loop','LOOP'))
    if 'list' in line.lower():
        print(line.replace('list','LIST'))

print("\n")

# 4) Number Aggregator From File
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/scores.txt')
score = path.read_text().splitlines()
print(score)
sum = 0
avgs = 0
int_nums = []

for numbers in score:
    int_nums.append(float(numbers))

for int_num in int_nums:
    sum += int_num
print(f"Total Sum:{sum}")

for int_num in int_nums:
    avgs = sum/len(int_nums)
print(f"Average Score: {avgs:.2f}")

print("\n")

# 5) Continous sequence finder with line tracking
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/Pi_sample.txt')
lines_f = path.read_text().splitlines()
user_input = input("Enter Sequence to find: ")
line_number = 0
lines_found = []

string = ''
coomets = path.read_text().splitlines()

for comnets in coomets:
    string += comnets
print(f"Sequence '{user_input}'found at character index: {string.find(user_input)}")

for line_f in lines_f:

    if user_input in line_f:
        line_number += 1
        lines_found.append(line_number)
        continue

    else:
        print(f"Sequence {user_input} not found in the file ")
        break

print(f"Found on line number(s): {lines_found}")

print("\n")

# 6) Dynamic Multi-Pattern Replacer & Audit
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pyhton_learning.txt')
comments = path.read_text().splitlines()
print(comments)
replacements = {
    'python': 'Python 3',
    'Lists': 'Dynamic Arrays',
    'Classes': 'Object Blueprints'
}

replacement = 0

for comment in comments:
    for keys,values in replacements.items():
        if keys.lower() in comment.lower():
            new_variales = comment.replace(keys,values)
            replacement += 1
            if keys.lower() in new_variales.lower():
                brand_new = new_variales.replace(keys,values)
                print(brand_new)
            else:
                print(new_variales)

print(f"Total replacement of key-values are: {replacement}")