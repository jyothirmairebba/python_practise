employee = {
    "name": "John",
    "age": 25
}

print(employee.keys())
print(employee.values())
print(employee.items())
print(employee.get("name"))

employee.update({"salary": 50000})

print(employee)