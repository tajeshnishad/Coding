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
# 1) Simple Expense Logger 