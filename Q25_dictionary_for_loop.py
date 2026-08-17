employee = {
    "name": "John",
    "age": 25,
    "salary": 50000
}

# Read keys
for key in employee:
    print(key)

# Read values
for value in employee.values():
    print(value)

# Read key and value
for key, value in employee.items():
    print(key, value)