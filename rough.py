from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/rough.txt")
try:
    comments = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print("File is not present in these folder")
else:
    words = comments.split()
    words_count = len(words)
    print(words_count)