day = 3
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Other day")

# multiple values in one case
color = "green"
match color:
    case "red" | "orange":
        print("Warm color")
    case "green" | "blue":
        print("Cool color")
    case _:
        print("Unknown color")

# case with a condition (guard)
score = 85
match score:
    case s if s >= 90:
        print("Grade A")
    case s if s >= 75:
        print("Grade B")
    case _:
        print("Grade C or below")

# matching a tuple
point = (0, 5)
match point:
    case (0, 0):
        print("Origin")
    case (0, y):
        print("On the y-axis at", y)
    case (x, 0):
        print("On the x-axis at", x)
    case _:
        print("Somewhere else")

# matching a command
command = "go north"
match command.split():
    case ["go", direction]:
        print("Going", direction)
    case ["quit"]:
        print("Bye")
    case _:
        print("Unknown command")

#Output:
Wednesday
Cool color
Grade B
On the y-axis at 5
Going north