from random import randint
class Die:
    def __init__(self,sides=6):
        self.sides = sides

    def roll_die(self):
        print(f"Die has been rolled = {randint(1,self.sides)}")

die_1 = Die()
die_1.roll_die()

die_2 = Die(10)
die_2.roll_die()

die_3 = Die(4)
die_3.roll_die()

die_4 = Die(20)
die_4.roll_die()

die_5 = Die(30)
die_5.roll_die()

die_6 = Die()
die_6.roll_die()

die_7 = Die(50)
die_7.roll_die()

from random import randint
class Dice:
    def __init__(self,sides=100):
        self.sides = sides

    def roll_dice(self):
        print(f"Your dice has been rolled: {randint(1,self.sides)}")

dice_1 = Dice()
dice_1.roll_dice()

print("\n")

# 9-14 Lootery
lottery_pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'A', 'B', 'C', 'D', 'E']
randdom_lottery_tkt = []
from random import choice
while len(randdom_lottery_tkt) != 4:
    rndom_lottery = choice(lottery_pool)
    randdom_lottery_tkt.append(rndom_lottery)

print(f"Any tkt matching these 4 numbers or letters wins a prize:{randdom_lottery_tkt}")

print("\n")

# 9-15)Lottery Analysis
from random import choice

lottery_pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'A', 'B', 'C', 'D', 'E', 'T', 'N']
my_ticket = [1, 'T', 5, 'N']

iteration = 0
won = False

while not won:
    iteration += 1
    

    value = []
    while len(value) < 4:
        item = choice(lottery_pool)
        if item not in value:
            value.append(item)
            
    if value == my_ticket:
        won = True

print(f"Winning Ticket found!\nIt took {iteration} iterations to pull a winning ticket.")

print("\n")

# Problem) The sqcurity pin cracker
from random import choice
code_pool = [1, 2, 3, 4, 'A', 'B', 'C', 'D']
user_code = ['C', 2, 'A']
flag = False
iteration = 0
while flag is not True:
    value = []
    iteration += 1
    while len(value) < 3:
        item = choice(code_pool)
        value.append(item)

    if value == user_code:
        flag = True
        print(f"Access Granted\n"
              f"Target code matched in {iteration} attempt.")