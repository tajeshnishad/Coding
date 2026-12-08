from pathlib import Path

def count_words(path):
    '''Count the approximate number of words in a file.'''
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print('Sorry, file is not availble')

    else:
        words = contents.split()
        words_count = len(words)
        print(f"These file has about {words_count}")

path = Path("/Users/tajeshnishad/VS code/Coding/pg19002.txt")
count_words(path)

rough = Path("/Users/tajeshnishad/VS code/Coding/rough.txt")
count_words(rough)

davy_goblin = Path("/Users/tajeshnishad/VS code/Coding/pg25031.txt")
count_words(davy_goblin)

print("\n")

filenames = ["/Users/tajeshnishad/VS code/Coding/pg19002.txt","/Users/tajeshnishad/VS code/Coding/rough.txt",'siddhartha.txt',"/Users/tajeshnishad/VS code/Coding/pg25031.txt"]
for filename in filenames:
    path = Path(filename)
    count_words(path)