age = 20
if age >= 18:
    print("Adult")
else:
    print("Minor")

# if / elif / else
marks = 72
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")

# combining conditions
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")

# nested if
num = 8
if num > 0:
    if num % 2 == 0:
        print("Positive even")
    else:
        print("Positive odd")

# one-line conditional
status = "Pass" if marks >= 40 else "Fail"
print(status)

# truthy check
items = []
if not items:
    print("List is empty")

#Output:
Adult
Grade C
Entry allowed
Positive even
Pass
List is empty