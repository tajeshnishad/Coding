from pathlib import Path
import json

numbers = [2,3,5,8,11,44,12]   #Data

path = Path("numbers.json")    #Address
contents = json.dumps(numbers)
path.write_text(contents)
#address.write_text(data)
print(path.read_text())
print(type(path.read_text()))

print("\n")

from pathlib import Path
import json
path = Path("numbers.json")
contents = path.read_text()

numbers = json.loads(contents)
print(numbers)
print(type(numbers))

print("\n")

from pathlib import Path
import json
names = ['tajesh nishad','naveen kumar','bharat','akash']
path = Path("names.json")   # addess
contents = json.dumps(names) # data
path.write_text(contents)

print("\n")

from pathlib import Path
import json
path = Path("names.json")
contents = path.read_text()
names = json.loads(contents)

print(names)
print(type(names))