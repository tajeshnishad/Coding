from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/pi_million.txt')
content = path.read_text()
print(content)
print("\n")
pi_string = ''
lines = content.splitlines()
for line in lines :
    pi_string += line

print(pi_string[:52])
print(len(pi_string))