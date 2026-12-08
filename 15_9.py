from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/pg19002.txt")

try:
    content = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print("Sorry! Your file isn't available")

else:
    words = content.split()
    words_count = len(words)
    print(f"Total words are {words_count}")