name = input("Enter student name: ")

m1 = int(input("Enter marks in English: "))
m2 = int(input("Enter marks in Maths: "))
m3 = int(input("Enter marks in Physics: "))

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