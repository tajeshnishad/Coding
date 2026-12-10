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
# from pathlib import Path
# import json

# path = Path("lucky_number.json")
# lucky_number = int(input("Enter your lucky number: "))
# comments = json.dumps(lucky_number)
# path.write_text(comments)

# comments_reader = path.read_text()
# lucky_ = json.loads(comments_reader)
# print(lucky_ ,type(lucky_))

# print("\n")

# 3) Three Favourite Food(list)
# approach 1
# from pathlib import Path
# import json

# path = Path("fav_food.json")
# food = input("Enter your 3 favorite food'swith SPACE in btwn:\n")
# comments = json.dumps(food.split())
# path.write_text(comments.title())

# comments_read = path.read_text()
# print(json.loads(comments_read))

# # approach 2
# from pathlib import Path
# import json

# path = Path("fav_food.json")

# food =[]

# while True:
#     input_food = input(f"Enter any 3 fav food name: ")
#     food.append(input_food.title())
#     if len(food) == 3:
#         print(food)
#         break

# comments = json.dumps(food)
# path.write_text(comments)

# comments_read = path.read_text()
# print(json.loads(comments_read))

# print("\n")

# 4)Simple User Card (Directionary)
from pathlib import Path
import json

path = Path('dictionary.json')

name = input("Enter your name: ")
city = input("Enter your city: ")

dictionary = f"'name': {name.title()}, 'city': {city.title()}"

dictionary_j = json.dumps(dictionary)
path.write_text(dictionary_j)

dictionary_r = path.read_text()
dictionary_j_r = json.loads(dictionary_r)
print(dictionary_j_r)