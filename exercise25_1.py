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

print("\n")

# 10-5.1) Workout Log Builder
from pathlib import Path
path = Path("/users/tajeshnishad/VS code/Coding/workout_log.txt")
workouts = []
while True:
    user_inpt = input("Enter workout exercise and Rep (e.g., 'Pushup: 25') or 'done' to finish:")
    if user_inpt.lower() == 'done':
        print('Successfully saved 2 entries to workout_log.txt')
        break
    else:
        print(f"finished: {user_inpt}")
        workouts.append(user_inpt)
print(workouts)

print("\n")
data_string = ''
for workout in workouts:
    data_string += f"{workout}\n"
    print(f"Data Logged: {workout}")
path.write_text(data_string)
print(path.read_text())