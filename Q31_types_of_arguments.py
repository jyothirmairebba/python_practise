# Q28 - Types of Arguments


# 1. Positional Arguments
def employee(name, age):
    print("Name:", name)
    print("Age:", age)


employee("John", 25)
employee("David", 30)
employee("Ravi", 28)


# 2. Keyword Arguments
def student(name, marks):
    print("Name:", name)
    print("Marks:", marks)


student(name="John", marks=80)
student(name="David", marks=90)
student(name="Ravi", marks=75)


# 3. Default Arguments
def greet(name, message="Welcome"):
    print(name, message)


greet("John")
greet("David", "Good Morning")
greet("Ravi")