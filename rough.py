from pathlib import Path
import json

path = Path("rough_name.json")

rough_name = input("Enter your name: ")
path_j = json.dumps(rough_name.title())
path.write_text(path_j)

rough_name_r = path.read_text()
rough_name_r_j = json.loads(rough_name_r)
print(rough_name_r_j)