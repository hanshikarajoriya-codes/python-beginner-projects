# basic counter
count = 1
while count <= 5:
    print(count)
    count += 1

# sum of numbers
total = 0
n = 1
while n <= 10:
    total += n
    n += 1
print("Sum:", total)

# break: stop early
i = 0
while True:
    if i == 3:
        break
    print("i is", i)
    i += 1

# continue: skip a value
j = 0
while j < 5:
    j += 1
    if j == 3:
        continue
    print("j is", j)

# else runs when the loop ends without break
k = 0
while k < 3:
    k += 1
else:
    print("Loop finished")

# countdown
n = 3
while n > 0:
    print(n)
    n -= 1
print("Go!")

#Output:
1
2
3
4
5
Sum: 55
i is 0
i is 1
i is 2
j is 1
j is 2
j is 4
j is 5
Loop finished
3
2
1
Go!