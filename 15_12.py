from pathlib import Path
import json

user_name = input("What is your name? ")
path = Path("user_name.json")
content = json.dumps(user_name)
path.write_text(content.title())
print(f"We will remember you whenever you login back {user_name}")