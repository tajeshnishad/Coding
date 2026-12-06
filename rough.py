from pathlib import Path
path = Path('/Users/tajeshnishad/VS code/Coding/Pi_sample.txt')

string = ''
coomets = path.read_text().splitlines()
for comnets in coomets:
    string += comnets
print(string)
print(string.find('1428'))