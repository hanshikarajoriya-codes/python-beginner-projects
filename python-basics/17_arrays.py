from array import array

nums = array("i", [1, 2, 3, 4])
print(nums)
print(type(nums))
print(len(nums))

# indexing and slicing
print(nums[0], nums[-1])
print(nums[1:3])

# adding and removing
nums.append(5)
nums.insert(1, 10)
print(nums)
nums.remove(10)
print(nums)
last = nums.pop()
print(last, nums)

# changing an item
nums[0] = 100
print(nums)

# looping
for n in nums:
    print(n)

# sum, min, max
print(sum(nums), min(nums), max(nums))

# index and count
print(nums.index(3), nums.count(2))

# reverse and convert to a list
nums.reverse()
print(nums)
print(nums.tolist())

# array of decimals
prices = array("d", [1.5, 2.5])
print(prices)

# nested list as a 2D array
matrix = [[1, 2, 3], [4, 5, 6]]
print(matrix[1][2])
for row in matrix:
    print(row)

# arrays only accept their type
# nums.append("a")   # uncomment to see the TypeError

#Output:
array('i', [1, 2, 3, 4])
<class 'array.array'>
4
1 4
array('i', [2, 3])
array('i', [1, 10, 2, 3, 4, 5])
array('i', [1, 2, 3, 4, 5])
5 array('i', [1, 2, 3, 4])
array('i', [100, 2, 3, 4])
100
2
3
4
109 2 100
2 1
array('i', [4, 3, 2, 100])
[4, 3, 2, 100]
array('d', [1.5, 2.5])
6
[1, 2, 3]
[4, 5, 6]