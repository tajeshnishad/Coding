from pathlib import Path
import json

path = Path("fav_num.json")

# Storing Fav. number
fav_numbers = int(input("Plz enter your fav.: "))
comments = json.dumps(fav_numbers)
path.write_text(comments)

print("\n")

#Reading fav. number
comments_r = path.read_text()
print(f"Your fav. number is : {json.loads(comments_r)}")