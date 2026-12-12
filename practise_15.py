# # 0)Adding to an existing JSON file
# from pathlib import Path
# import json

# path = Path("foods.json")
# if path.exists():                                          # Line 7
#     foods = json.loads(path.read_text())                   # Line 8
# else:                                                      # Line 9
#     foods = []                                             # Line 10

# new_food = input("Add a favorite food: ").strip().title()  # Line 13
# foods.append(new_food)                                     # Line 14

# path.write_text(json.dumps(foods))                         # Line 17
# print("Updated list:", foods)                              # Line 18

# # 1) Movie Wachlist Appender 
# from pathlib import Path
# import json

# path = Path("watchlist.json")

# if path.exists():
#     watchlist = json.loads(path.read_text())

# else:
#     watchlist = []

# movies_watchlist = input("Enter the movie to put in watchlist: ").strip().title()
# watchlist.append(movies_watchlist)

# path.write_text(json.dumps(watchlist))

# print("\n")

# # 2) Daily Running Distance Log
# from pathlib import Path
# import json

# path = Path("runs.json")
# if path.exists():
#     runs = json.loads(path.read_text())
# else:
#     runs = []

# run = float(input("Enter the km's you ran today: "))
# runs.append(run)
# path.write_text(json.dumps(runs))

# print(json.loads(path.read_text()))

# print("\n")

# # # 3) Grocerry shopping List
# from pathlib import Path
# import json

# path =Path("groceries.json")
# if path.exists():
#     grocries = json.loads(path.read_text())
# else:
#     grocries = []

# grocry = input("Enter the grocries: ").strip().title()
# grocries.append(grocry)
# path.write_text(json.dumps(grocries))
# print(len(json.loads(path.read_text())))

# # 4) Mock Test Score History 
# from pathlib import Path
# import json

# path = Path("scores.json")

# if path.exists():
#     scores = json.loads(path.read_text())

# else:
#     scores = []

# score = int(input("Enter your score plzz: "))
# scores.append(score)
# path.write_text(json.dumps(scores))
# print(f"Maximum Marks: {max(json.loads(path.read_text()))}")

# print("\n")

# from pathlib import Path
# import json

# path =Path("cities.json")
# if path.exists():
#     cities = json.loads(path.read_text())
# else:
#     cities = []

# city = input("Enter the city name: ").strip().title()
# cities.append(city)
# path.write_text(json.dumps(cities))
# len = len(json.loads(path.read_text(encoding='utf-7')))
# string = json.loads(path.read_text(encoding='utf-7'))
# print(f"Latest: {string[len-1]} ")

print("\n")

# 2) Bike Trip Card
from pathlib import Path
import json

destination = input("Enter your Destination: ").strip().title()
distance_km = int(input("Enter distance in km: "))

bike_trip_card = {"destinamtion": destination,
                  "distance": distance_km}

path = Path("trip.json")

comments = json.dumps(bike_trip_card)
path.write_text(comments)

print(json.loads(path.read_text()))