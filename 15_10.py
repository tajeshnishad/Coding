from pathlib import Path

def count_words(path):

    try:
        comments = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass

    else:
        words = comments.split()
        words_count = len(words)
        print(f"Your file has {words_count} words in it!")

filenames = ["/Users/tajeshnishad/VS code/Coding/pg19002.txt","/Users/tajeshnishad/VS code/Coding/rough.txt",'siddhartha.txt',"/Users/tajeshnishad/VS code/Coding/pg25031.txt"]
for filename in filenames:
    file = Path(filename)
    count_words(file)