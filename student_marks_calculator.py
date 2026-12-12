name = input("Enter student name: Rahul ")

m1 = int(input("Enter marks in English: 80 "))
m2 = int(input("Enter marks in Maths: 90 "))
m3 = int(input("Enter marks in Physics: 70 "))

total = m1 + m2 + m3
percentage = total / 3

print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", percentage, "%")

if percentage >= 33:
    print("Result: PASS")
else:
    print("Result: FAIL")

#Output:
Name: Rahul
Total Marks: 240 / 300
Percentage: 80.0 %
Result: PASS