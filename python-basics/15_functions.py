# basic function
def greet():
    print("Hello!")

greet()

# parameters
def greet_user(name):
    print("Hello,", name)

greet_user("Ada")

# return a value
def add(a, b):
    return a + b

result = add(3, 4)
print(result)

# default argument
def power(base, exp=2):
    return base ** exp

print(power(5))
print(power(2, 3))

# keyword arguments
def intro(name, city):
    print(name, "lives in", city)

intro(city="London", name="Ada")

# *args: any number of arguments
def total(*nums):
    return sum(nums)

print(total(1, 2, 3, 4))

# **kwargs: any number of keyword arguments
def show(**info):
    for key, value in info.items():
        print(key, "->", value)

show(name="Ada", age=20)

# return multiple values
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([4, 1, 9, 3])
print(low, high)

# a function that uses a loop
def average(marks):
    return sum(marks) / len(marks)

print(average([80, 90, 70]))

#Output:
Hello!
Hello, Ada
7
25
8
Ada lives in London
10
name -> Ada
age -> 20
1 9
80.0