# global vs local
x = 10

def show():
    x = 5          # a new local x
    print("Inside:", x)

show()
print("Outside:", x)

# a function can read a global
name = "Ada"

def greet():
    print("Hello,", name)

greet()

# global keyword: change a global inside a function
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print("Count:", count)

# local variables don't exist outside
def make_local():
    secret = 42
    print(secret)

make_local()
# print(secret)   # uncomment to see the NameError

# nested functions and nonlocal
def outer():
    msg = "hi"

    def inner():
        nonlocal msg
        msg = "hello"

    inner()
    print(msg)

outer()

# parameters are local too
def double(n):
    n = n * 2
    return n

num = 4
print(double(num))
print(num)

# LEGB rule: Local, Enclosing, Global, Built-in
y = "global"

def outer2():
    y = "enclosing"

    def inner2():
        y = "local"
        print(y)

    inner2()
    print(y)

outer2()
print(y)

#Output:
Inside: 5
Outside: 10
Hello, Ada
Count: 2
42
hello
8
4
local
enclosing
global
