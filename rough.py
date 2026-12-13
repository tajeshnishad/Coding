scorebook = {
    "math": [72, 78],
    "english": [81, 85],
}

subject = input("Enter the subj name to enter makrs of it: ")
for key,value in scorebook.items():
    if subject in scorebook:
        score = input("Enter the make to put in it.\nTo stop enter 'q': ")
        if score == 'q':
            break
        else:
            value.append(score)

if subject not in scorebook:
    scores = int(input("Enter the make to put in it: "))
    scorebook[subject] = [scores]

print(scorebook)