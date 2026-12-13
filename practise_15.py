from pathlib import Path
import json

# 0)Adding to an existing JSON file
from pathlib import Path
import json

path = Path("foods.json")
if path.exists():                                          # Line 7
    foods = json.loads(path.read_text())                   # Line 8
else:                                                      # Line 9
    foods = []                                             # Line 10

new_food = input("Add a favorite food: ").strip().title()  # Line 13
foods.append(new_food)                                     # Line 14

path.write_text(json.dumps(foods))                         # Line 17
print("Updated list:", foods)                              # Line 18

# 1) Movie Wachlist Appender 
from pathlib import Path
import json

path = Path("watchlist.json")

if path.exists():
    watchlist = json.loads(path.read_text())

else:
    watchlist = []

movies_watchlist = input("Enter the movie to put in watchlist: ").strip().title()
watchlist.append(movies_watchlist)

path.write_text(json.dumps(watchlist))

print("\n")

# 2) Daily Running Distance Log
from pathlib import Path
import json

path = Path("runs.json")
if path.exists():
    runs = json.loads(path.read_text())
else:
    runs = []

run = float(input("Enter the km's you ran today: "))
runs.append(run)
path.write_text(json.dumps(runs))

print(json.loads(path.read_text()))

print("\n")

# # 3) Grocerry shopping List
from pathlib import Path
import json

path =Path("groceries.json")
if path.exists():
    grocries = json.loads(path.read_text())
else:
    grocries = []

grocry = input("Enter the grocries: ").strip().title()
grocries.append(grocry)
path.write_text(json.dumps(grocries))
print(len(json.loads(path.read_text())))

# 4) Mock Test Score History 
from pathlib import Path
import json

path = Path("scores.json")

if path.exists():
    scores = json.loads(path.read_text())

else:
    scores = []

score = int(input("Enter your score plzz: "))
scores.append(score)
path.write_text(json.dumps(scores))
print(f"Maximum Marks: {max(json.loads(path.read_text()))}")

print("\n")

from pathlib import Path
import json

path =Path("cities.json")
if path.exists():
    cities = json.loads(path.read_text())
else:
    cities = []

city = input("Enter the city name: ").strip().title()
cities.append(city)
path.write_text(json.dumps(cities))
len = len(json.loads(path.read_text(encoding='utf-7')))
string = json.loads(path.read_text(encoding='utf-7'))
print(f"Latest: {string[len-1]} ")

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

print("\n")

# 3) Multi-User Morning Run Tracker
from pathlib import Path
import json

path = Path("multi_mor_tracer.json")


def mutli_user(path):
    if path.exists():
        read_path = json.loads(path.read_text()) #dictionary
        user_name = input("Enter your user name: ") #key
        if user_name in read_path: #key in dic.
            km_run = int(input("Enter km's ran today and enter 'q' to stop: "))
            read_path[user_name].append(km_run)
            
        else:
            km_run = int(input("Enter km's run in 1 day: "))

    else:
        user_name = input("Enter your user name: ")
        km_run = int(input("Enter km's run in 1 day: "))
        user_tracker = {user_name:km_run}
        user_tracker[user_name]=[km_run]
        path.write_text(json.dumps(user_tracker))

mutli_user(path)

print("\n")
# 3.1) Subject wise study hours tracker
from pathlib import Path
import json

path = Path("study_log.json")

def user_studies_log(path):
    if path.exists():
        data_log = json.loads(path.read_text())

    else:
        data_log = {}

    user_name = input("Enter your user name: ").strip().title()
    hr_studied = float(input("Enter the no. of hrs studied: "))

    if user_name in data_log:
        data_log[user_name].append(hr_studied)

    else:
        data_log[user_name] = [hr_studied]

    path.write_text(json.dumps(data_log))

user_studies_log(path)

print("\n")

# 4) Pantry Inventry manager 
path = Path("pantry.json")

def pantry_manager(path):
    if path.exists():
        pantry_data = json.loads(path.read_text())
    else:
        pantry_data = {}

    item = input("Enter the item name: ")

    if item in pantry_data:
        action = input(f"What action you want to perfor with {item} 'use/add': ").strip().lower()
        if action == 'add':
            add_quantity = int(input("Enter the quantity to 'add': "))
            pantry_data[item] += add_quantity
            
        if action == 'use':
            action_quantity = int(input("Enter the quantity to 'use': "))
            if action_quantity > pantry_data[item]:
                print("Warning quantity of these item is less.")
            else:
                pantry_data[item] -= action_quantity
                

    else:
        quantity = int(input("Enter the quantity: "))
        pantry_data[item] = quantity

    path.write_text(json.dumps(pantry_data))

pantry_manager(path)

print("\n")

# 5) Safe expense and category tracker
path = Path("expenses_by_cat.json")

def load_expenses(path):
    if path.exists():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            return {}
    else:
        return{}

# def save_expenses(path, expenses):
#     path.write_text(json.dumps(expenses,indent=4))  #what is indent 4

def add_expense(path):
    expenses = load_expenses(path)

    category = input("Enter category: ").strip().title()
    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid amount. Please enter a valid number.")
        return
    
  
    if amount <= 0:
        print("Amount must be greater than 0.")
        return
    
    if category in expenses:
        try:
            expenses[category].append(amount)
        except ValueError:
            print("Invalid amount. Please enter a valid number.")

    else:
        expenses[category] = [amount]

    path.write_text(json.dumps(expenses))

load_expenses(path)
add_expense(path)