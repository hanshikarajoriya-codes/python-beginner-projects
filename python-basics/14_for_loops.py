# loop over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# range()
for i in range(5):
    print(i)

for i in range(2, 6):
    print(i)

for i in range(0, 10, 2):
    print(i)

# loop over a string
for ch in "Hi!":
    print(ch)

# enumerate: index and value
for index, fruit in enumerate(fruits):
    print(index, fruit)

# break and continue
for n in range(1, 8):
    if n == 3:
        continue
    if n == 6:
        break
    print("n is", n)

# else runs when the loop ends without break
for n in range(3):
    print(n)
else:
    print("Done")

# sum with a loop
total = 0
for n in range(1, 6):
    total += n
print("Sum:", total)

# nested loop: multiplication table
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()

# loop over a dictionary
student = {"name": "Ada", "age": 20}
for key, value in student.items():
    print(key, "->", value)

#Outlut:
apple
banana
cherry
0
1
2
3
4
2
3
4
5
0
2
4
6
8
H
i
!
0 apple
1 banana
2 cherry
n is 1
n is 2
n is 4
n is 5
0
1
2
Done
Sum: 15
1 2 3 
2 4 6 
3 6 9 
name -> Ada
age -> 20