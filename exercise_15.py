# 1) File Reading and strip
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/favourite_languages.txt')
comments = path.read_text()
lines = comments.splitlines()
number = 0 
for line in lines:
    number += 1
    print(f"{number}: {line.strip()}")
