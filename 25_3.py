# 10-11) Favorite Number 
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

print("\n")

# 10-12) Favorite number remembered
from pathlib import Path
import json

def fav_number(path):

    if path.exists():
        comment_r = path.read_text()
        comment_r_j = json.loads(comment_r)
        print(f"I remembers you told me earlier\nYour fav. number was: {comment_r_j}")
        
        
    else:
        favo_number = input("Enter your favorite number: ")
        comment_= json.dumps(favo_number)
        path.write_text(comment_)

path =Path("favo_number.json")
fav_number(path)