colors = ("red", "green", "blue")
print(colors)
print(len(colors))
print(type(colors))

# indexing and slicing
print(colors[0], colors[-1])
print(colors[0:2])

# tuples can't be changed
# colors[0] = "pink"   # uncomment to see the TypeError

# single-item tuple needs a comma
single = ("red",)
print(type(single), type(("red")))

# unpacking
r, g, b = colors
print(r, g, b)

# methods and membership
nums = (1, 2, 2, 3)
print(nums.count(2), nums.index(3))
print("green" in colors)

# convert to list to "change" a tuple
temp = list(colors)
temp.append("yellow")
colors = tuple(temp)
print(colors)

# looping
for c in colors:
    print(c)

#Output:
('red', 'green', 'blue')
3
<class 'tuple'>
red blue
('red', 'green')
<class 'tuple'> <class 'str'>
red green blue
2 3
True
('red', 'green', 'blue', 'yellow')
red
green
blue
yellow