# 10-4) Guest
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/guest.txt')
path_name = input(f"Please enter your name: ")
path.write_text(f"Hello! Your name is {path_name.title()}")
print(path.read_text())

print("\n")

