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

print("Rolling the six sided die 10 times")
for i in range(10):
    die0.roll_die()

   
print("\nRolling the 10 sided die 10 times")
for i in range(10):
   die1.roll_die()



print("\nRolling the 20 sided die 10 times")
for i in range(10):
  die2.roll_die()
