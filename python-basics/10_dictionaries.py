student = {"name": "Ada", "age": 20, "city": "London"}
print(student)
print(len(student))
print(type(student))

# accessing values
print(student["name"])
print(student.get("age"))
print(student.get("grade", "N/A"))

# adding and changing
student["grade"] = "A"
student["age"] = 21
print(student)

# removing
student.pop("city")
del student["grade"]
print(student)

# keys, values, items
print(student.keys())
print(student.values())
print(student.items())

# membership checks keys
print("name" in student)
print("Ada" in student)

# looping
for key, value in student.items():
    print(key, "->", value)

# nested dictionary
school = {"s1": {"name": "Ada", "marks": 90}, "s2": {"name": "Sam", "marks": 85}}
print(school["s2"]["marks"])

#Output:
{'name': 'Ada', 'age': 20, 'city': 'London'}
3
<class 'dict'>
Ada
20
N/A
{'name': 'Ada', 'age': 21, 'city': 'London', 'grade': 'A'}
{'name': 'Ada', 'age': 21}
dict_keys(['name', 'age'])
dict_values(['Ada', 21])
dict_items([('name', 'Ada'), ('age', 21)])
True
False
name -> Ada
age -> 21
85