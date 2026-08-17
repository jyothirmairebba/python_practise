class Employee:

    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary


employee = Employee("John", 25, 50000)

print(employee.name)
print(employee.age)
print(employee.salary)