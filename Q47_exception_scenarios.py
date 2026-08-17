# Example 1 — Division by zero
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 2 — Invalid integer conversion
try:
    number = int("abc")

except ValueError:
    print("Invalid number")


# Example 3 — Index error
try:
    numbers = [10, 20, 30]

    print(numbers[5])

except IndexError:
    print("Index does not exist")
