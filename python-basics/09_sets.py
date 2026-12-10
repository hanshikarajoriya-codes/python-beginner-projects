fruits = {"apple", "banana", "cherry"}
print(len(fruits))
print(type(fruits))

# sets ignore duplicates
nums = {1, 2, 2, 3, 3, 3}
print(nums)

# empty set needs set(), not {}
empty = set()
print(type(empty), type({}))

# adding and removing
fruits.add("mango")
fruits.discard("banana")
fruits.remove("apple")
print(len(fruits))

# membership
print("cherry" in fruits)

# set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)
print(a & b)
print(a - b)
print(a ^ b)

# remove duplicates from a list
data = [1, 2, 2, 3, 3]
print(list(set(data)))

# looping
for n in sorted(a):
    print(n)

#Outlut: 
3
<class 'set'>
{1, 2, 3}
<class 'set'> <class 'dict'>
2
True
{1, 2, 3, 4, 5, 6}
{3, 4}
{1, 2}
{1, 2, 5, 6}
[1, 2, 3]
1
2
3
4