is_student = True
has_job = False
print(is_student, has_job)
print(type(is_student))

# bool() and truthy/falsy values
print(bool(1), bool(0))
print(bool("hello"), bool(""))
print(bool([1, 2]), bool([]))
print(bool(None))

# comparisons return booleans
age = 20
print(age >= 18)
print(age == 21)

# combining booleans
print(is_student and has_job)
print(is_student or has_job)
print(not has_job)

#Output:
True False
<class 'bool'>
True False
True False
True False
False
True
False
False
True
True