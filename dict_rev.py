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

# 4) Grocery Bill Calculator
price_catalog = {'apple': 30, 'banana': 10, 'milk': 50, 'bread': 40}
customer_cart = {'apple': 3, 'milk': 2, 'bread': 1}

total_bill = 0
for item,quantitis in customer_cart.items():
    if item in price_catalog:
        print(f"{item}: {quantitis} X Rs{price_catalog[item]} = Rs{price_catalog[item]*quantitis}")
        total_bill += int(price_catalog[item]*quantitis)
print(f"Total Bill: Rs{total_bill}")

print("\n")

# prob 1) Vehicle Plate Registry
owners = ['rahul', 'priya', 'aman', 'sneha']
plate_numbers = ['CG-04-1234', 'CG-19-5678', 'CG-07-9012', 'CG-24-3456']
vehicle_registry = {}

for owner,no_plate in zip(owners,plate_numbers):
    vehicle_registry[owner.title()] = no_plate

print(vehicle_registry)

print("\n")

# Prob 2) Student Roll Number Mapper
students = ['amit', 'pooja', 'karan', 'neha']
roll_ids = [1001, 1002, 1003, 1004]

student_roster = {}
for student,roll in zip(students,roll_ids):
    student_roster[student.title()] = roll

print(student_roster)

print("\n")

# 3)Toll Plaza Vehicle Frequency Counter
toll_logs = ['car', 'bike', 'car', 'truck', 'car', 'bike', 'bus', 'truck']
traffic_summary = {}
for toll_log in toll_logs:
    if toll_log in traffic_summary:
        traffic_summary[toll_log] +=1
    else:
        traffic_summary[toll_log] = 1

print(traffic_summary)

print("\n")

# prob 4) Inventry Batch Counter
unpacked_parts = ['filter', 'spark_plug', 'filter', 'brake_pad', 'filter', 'spark_plug', 'oil_seal']

parts_stock = {}
for unpacked_part in unpacked_parts:
    if unpacked_part not in parts_stock:
        parts_stock[unpacked_part] = 1
    else:
        parts_stock[unpacked_part] += 1

print(parts_stock)

print("\n")

# prob 5)Candidates Ballot Tally
ballots = ['cand_A', 'cand_B', 'cand_A', 'cand_C', 'cand_B', 'cand_A', 'cand_B']
vote_tally = {}
for ballot in ballots:
    if ballot not in vote_tally:
        vote_tally[ballot] = 1
    else:
        vote_tally[ballot] +=1

print(vote_tally)

print("\n")

# Problem 1)Library Book Genre Organizer
books = ['Dune', '1984', 'The Hobbit', 'Foundation', 'Brave New World']
genres = ['Sci-Fi', 'Dystopian', 'Fantasy', 'Sci-Fi', 'Dystopian']

genere_catalog = {}


for genre,book in zip(genres,books):
    if genre not in genere_catalog:
        genere_catalog[genre] = [book]

    else:
        genere_catalog[genre].append(book)

print(genere_catalog)

print("\n")

#Problem 2) Student Course Enrolment Organizer
courses = ['Python', 'Networking', 'Python', 'Web Dev', 'Networking', 'Python']
students = ['Aman', 'Priya', 'Rahul', 'Sneha', 'Vikram', 'Neha']

course_roster = {}

for course,student in zip(courses,students):
    if course not in course_roster:
        course_roster[course] = [student]

    else:
        course_roster[course].append(student)

print(course_roster)

print("\n")

# problrm 3) Vehicle sservice Depot Organiser
services = ['Oil Change', 'Brake Service', 'Oil Change', 'General Inspection', 'Brake Service', 'Oil Change']
customers = ['Rahul', 'Priya', 'Aman', 'Sneha', 'Vikram', 'Neha']

servise_roster = {}

for service,customer in zip(services,customers):
    if service not in servise_roster:
        servise_roster[service] = [customer]

    else:
        servise_roster[service].append(customer)

print(servise_roster)

print("\n")

# Problem) Dictionary Inversion
lab_ips = {
    'terminal-1': '192.168.1.10',
    'terminal-2': '192.168.1.11',
    'terminal-3': '192.168.1.12',
    'admin-desk': '192.168.1.20'
}

lab_ips_1 ={}
for key,value in lab_ips.items():
    lab_ips_1[value] = key

print(lab_ips_1)

print("\n")

# Problem) Inversion with Grouping
vehicle_hubs = {
    'CG-04-A1': 'Raipur',
    'CG-07-B2': 'Bhilai',
    'CG-19-C3': 'Kanker',
    'CG-04-D4': 'Raipur',
    'CG-07-E5': 'Bhilai',
    'CG-19-F6': 'Kanker',
    'CG-04-G7': 'Raipur'
}

hub_to_vehicles = {}
for key,value in vehicle_hubs.items():
    
    if value not in hub_to_vehicles:
        hub_to_vehicles[value] = [key]
    
    else:
        hub_to_vehicles[value].append(key)
        
print(hub_to_vehicles)