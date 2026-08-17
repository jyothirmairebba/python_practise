number = 153

original = number
digits = len(str(number))
total = 0

while number > 0:

    digit = number % 10

    total = total + digit ** digits

    number = number // 10


if total == original:
    print("Armstrong number")
else:
    print("Not an Armstrong number")