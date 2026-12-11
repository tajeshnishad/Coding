# # 10-11) Favorite Number 
# from pathlib import Path
# import json

# path = Path("fav_num.json")

# # Storing Fav. number
# fav_numbers = int(input("Plz enter your fav.: "))
# comments = json.dumps(fav_numbers)
# path.write_text(comments)

# print("\n")

# #Reading fav. number
# comments_r = path.read_text()
# print(f"Your fav. number is : {json.loads(comments_r)}")

# print("\n")

# # 10-12) Favorite number remembered
# from pathlib import Path
# import json

# def fav_number(path):

#     if path.exists():
#         comment_r = path.read_text()
#         comment_r_j = json.loads(comment_r)
#         print(f"I remembers you told me earlier\nYour fav. number was: {comment_r_j}")
        
        
#     else:
#         favo_number = int(input("Enter your favorite number: "))
#         comment_= json.dumps(favo_number)
#         path.write_text(comment_)

# path =Path("favo_number.json")
# fav_number(path)

print("\n")

# 10-13) User Dictionary
# from pathlib import Path
# import json
# name = input("Enter your name: ")
# phone_number = int(input("Enter your number: "))
# city = input("Enter your city: ")

# user_dictionary = {"name": name.title(),
#                    "Ph. Number": phone_number,
#                    "city": city.title()}

# path =Path("user_dictionary.json")

# comments = json.dumps(user_dictionary)
# path.write_text(comments)
# print("\n")

# comments_re = path.read_text()
# comments_re_j = json.loads(comments_re)
# print(comments_re_j)
# print(comments_re_j['name'])

print("\n")

# 10-14) Verify User 
from pathlib import Path
import json


def verify_user(path):
    if path.exists():
        user__name_check = input("Please enter your username again to verify: ")
        comments_r = path.read_text()
        comments_r_j = json.loads(comments_r)
        
        if comments_r_j.lower() == user__name_check.strip().lower():
            print(f"Welcome Back! {comments_r_j}")

        else:
            print(f"Sorry! Username didn't matched")
            

    else:
        user_name = input("Please enter your user_name: ")
        comment_w = json.dumps(user_name)
        path.write_text(comment_w)
        print(f"Please remember your {user_name}\nWhen you come back we wil ask to verify you.")

path = Path("verfiy_user.json")
verify_user(path)

path_1 = Path("verify_user_1.json")
verify_user(path_1)