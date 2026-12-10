from pathlib import Path
import json

path = Path("user_name_ne.json")

if path.exists():
    contents_r = path.read_text()
    contents_r_j = json.loads(contents_r)
    print(f"Welcome Back! {contents_r_j}")

else:
    user_name = input("User plz enter your name: ")
    content_j = json.dumps(user_name.title())
    path.write_text(content_j)
    print(f"we will remember you whenever you will come back {user_name}")