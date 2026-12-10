from pathlib import Path
import json

path = Path("user_name.json")
username_r = path.read_text()
username_r_j = json.loads(username_r)
print(f"Welcome back! {username_r_j}")