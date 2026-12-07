# 10-4) Guest
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/guest.txt')
path_name = input(f"Please enter your name: ")
path.write_text(f"Hello! Your name is {path_name.title()}")
print(path.read_text())

print("\n")

# 10-5) Guest Book 
from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/guest_book.txt')
path_guests = []
while True:
    name = input("Enter guest names: ")
    if name.lower() == 'stop':
        break
    else:
        path_guests.append(name)
print(path_guests)
content = ''

for path_guest in path_guests:
    content += f"{path_guest}\n"
path.write_text(content)

print("\n")
print(f"Name of all the guest are:")
print(f"{path.read_text().title()}")