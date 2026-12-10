# 1)Favoutite Movie Saver
from pathlib import Path
import json

movie_name = input("Enter the movie name? ")
path = Path('movie.json')
content = json.dumps(movie_name)
path.write_text(content)

raw_data = path.read_text()
content_data = json.loads(raw_data)
print(content_data)

print("\n")

