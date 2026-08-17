# Example 1
def numbers():
    yield 1
    yield 2
    yield 3


for num in numbers():
    print(num)

# Example 2
def even_numbers():
    for i in range(2, 11, 2):
        yield i


for num in even_numbers():
    print(num)


# PART_2:-
# Example 1
def my_decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper


@my_decorator
def greet():
    print("Hello")


greet()

# Example 2
def login_required(func):

    def wrapper():
        print("Checking login")
        func()

    return wrapper


@login_required
def dashboard():
    print("Welcome to dashboard")


dashboard()