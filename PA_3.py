"""
Creating a class that roles dies
"""
from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides   
    def roll_die(self):
       print (randint(1, self.sides))

die0 = Die()
die1 = Die(10)
die2 = Die(20)

for i in range(10):
   die0.roll_die()


