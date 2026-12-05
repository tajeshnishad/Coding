from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/favourite_languages.txt")
print(path.read_text())
comment = path.read_text()
word = comment.split()
print(word)
print(len(word))