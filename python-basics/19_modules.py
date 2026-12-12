# import a whole module
import math
print(math.sqrt(16))
print(math.pi)
print(math.floor(3.7), math.ceil(3.2))
print(math.pow(2, 3))

# import one name, with an alias
from math import sqrt as root
print(root(25))

# see what a module contains
print("sqrt" in dir(math))

# statistics: handy for your marks calculator
import statistics
print(statistics.mean([80, 90, 70]))

# random
import random
n = random.randint(1, 10)
print(1 <= n <= 10)

# datetime
import datetime
print(type(datetime.date.today()))

# your own module (see below)
import helpers
print(helpers.square(7))
print(helpers.PI)

# __name__ is "__main__" when the file is run directly
print(__name__)

#Output:
4.0
3.141592653589793
3 4
8.0
5.0
True
80
True
<class 'datetime.date'>
49
3.14
__main__