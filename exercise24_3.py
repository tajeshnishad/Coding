# 9-13 Dice
from random import randint
class Die:
    def __init__(self,sides=6):
        self.sides = sides

    def roll_die(self):
        Roll_die = randint(self.sides)
        return Roll_die

