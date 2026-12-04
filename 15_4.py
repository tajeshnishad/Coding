from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/programming.txt')
path.write_text("I love Programming\nI also love my family")
print(path.read_text())
