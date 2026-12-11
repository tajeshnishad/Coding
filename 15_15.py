# from pathlib import Path
# import json


# def greet_users():
#     path = Path("username.json")
    
#     if path.exists():
#         comments_r = path.read_text()
#         print(f"Welcome back! {json.loads(comments_r)}")

#     else:
#         username = input("File is Empty!\nPlease enter your name: ")   
#         comments = json.dumps(username.upper())
#         path.write_text(comments)

# greet_users()

print("\n")

from pathlib import Path
import json

def greet_stored_username(path):
    
    if path.exists():
        usernme = path.read_text()
        username_j = json.loads(usernme)
        print(username_j)

    else:
        print(f"File '{path}' is empty!\nPlease upload data first")

def store_username(path):
    username = input("Enter your name: ") 
    comments = json.dumps(username.title())
    path.write_text(comments)

path = Path("username__new.json")
greet_stored_username(path)
# store_username(path)