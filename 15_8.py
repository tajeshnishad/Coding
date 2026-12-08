from pathlib import Path
path = Path("alice.txt")
try:
    print(path.read_text(encoding= 'utf-8'))
except FileNotFoundError:
    print(f"File {path} is not created in these location")