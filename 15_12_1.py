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

# # 4)Simple User Card (Directionary)
# from pathlib import Path
# import json

# path = Path('dictionary.json')

# name = input("Enter your name: ")
# city = input("Enter your city: ")

# dictionary = f"'name': {name.title()}, 'city': {city.title()}"

# dictionary_j = json.dumps(dictionary)
# path.write_text(dictionary_j)

# dictionary_r = path.read_text()
# dictionary_j_r = json.loads(dictionary_r)
# print(dictionary_j_r)

print("\n")

# 5) Vehicle Spec Card
from pathlib import Path
import json

path = Path("vehicle.json")

v_model = input("Enter Vehicle model name: ")
v_engine_cc = int(input("Enter Vehicle engine(cc): "))

vehicle_card = {'Model': v_model.title(),
                'Engine': v_engine_cc}


vehicle_j = json.dumps(vehicle_card)
path.write_text(vehicle_j)

vehicle_r = path.read_text()
vehicle_r_j = json.loads(vehicle_r)
print(vehicle_r_j)
print(f"Model of your car is: {vehicle_r_j['Model']}")
print(f"Engine(cc) power is: {vehicle_r_j['Engine']}")