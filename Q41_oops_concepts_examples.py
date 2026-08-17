# 1. Encapsulation
class Employee:

    def __init__(self):
        self.name = "John"

    def display(self):
        print(self.name)


employee = Employee()
employee.display()

# 2. Inheritance
class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):

    def bark(self):
        print("Barking")


dog = Dog()

dog.eat()
dog.bark()

# 3. Polymorphism
class Dog:

    def sound(self):
        print("Bark")


class Cat:

    def sound(self):
        print("Meow")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

# 4. Abstraction
from abc import ABC, abstractmethod


class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car started")


car = Car()
car.start()

# 5. Inheritance + Reuse
class Parent:

    def display(self):
        print("Parent method")


class Child(Parent):
    pass


obj = Child()

obj.display()