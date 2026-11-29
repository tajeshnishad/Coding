# 1) Contact Directory Builder 
names = ['alice','bob','charlie','diana']
extentions = [101,102,103,104]
phone_book = {}
for i in range(len(names)):
    name = names[i].title()
    ext = extentions[i]
    phone_book[name] = ext

print(phone_book)

for name,extension in zip(names,extentions):
    phone_book[name.title()] = extension

print(phone_book)

# 2)Word frequency counter
search_terms = ['python','code','python','loop','dict','code','python']
term_count = {}
count=0
for term in search_terms:
    if term in term_count:
        term_count[term] += 1
    else:
        term_count[term] = 1
print(term_count)

print("\n")

# 3) Passing Grade Filter
scores = {
    'Rahul': 78,
    'Priya': 42,
    'Aman': 89,
    'Sneha': 35,
    'Vikram': 55
}
passed_student = {}
for name,values in scores.items():
    if values >= 50:
        passed_student[name] = values

print(passed_student)

4