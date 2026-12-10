fruits = ["apple", "banana", "cherry"]
print(fruits)
print(len(fruits))

# indexing and slicing
print(fruits[0], fruits[-1])
print(fruits[0:2])

# adding and removing
fruits.append("mango")
fruits.insert(1, "orange")
print(fruits)
fruits.remove("banana")
print(fruits)
last = fruits.pop()
print(last, fruits)

# changing an item
fruits[0] = "grape"
print(fruits)

# sorting and math
nums = [4, 1, 3, 2]
nums.sort()
print(nums)
nums.reverse()
print(nums)
print(sorted(nums), min(nums), max(nums), sum(nums))

# membership and looping
print("cherry" in fruits)
for f in fruits:
    print(f)



Output:
['apple', 'banana', 'cherry']
3
apple cherry
['apple', 'banana']
['apple', 'orange', 'banana', 'cherry', 'mango']
['apple', 'orange', 'cherry', 'mango']
mango ['apple', 'orange', 'cherry']
['grape', 'orange', 'cherry']
[1, 2, 3, 4]
[4, 3, 2, 1]
[1, 2, 3, 4] 1 4 10
True
grape
orange
cherry