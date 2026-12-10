# # 1)Favoutite Movie Saver
# from pathlib import Path
# import json

# movie_name = input("Enter the movie name? ")
# path = Path('movie.json')
# content = json.dumps(movie_name)
# path.write_text(content)

# raw_data = path.read_text()
# content_data = json.loads(raw_data)
# print(content_data)

print("\n")

# 2) Lucky Number Storage
from pathlib import Path
import json

path = Path("lucky_number.json")
lucky_number = int(input("Enter your lucky number: "))
comments = json.dumps(lucky_number)
path.write_text(comments)

comments_reader = path.read_text()
lucky_ = json.loads(comments_reader)
print(lucky_ ,type(lucky_))