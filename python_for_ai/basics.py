name = "Dipesh Wadhwani"
age = 18
purpose = "Becoming best version of himself, building cool things , be on the top of everything , be a polymath, and a good person."

print(name)
print(age)
print(purpose)

# using if else 

if age >= 18:
    print("You are adult now")


# Tpecasing and Type conversion 

#What is type casting?
#Type casting means converting a value from one data type into another 

age = "19"
print(age)
print(type(age))     # This will show 'str' because 19 is in "" , to convert this into int we will do ...


age = "19"

age = int(age)      # This is Type casting , here now age is in int form now 
print(age)
print(type(age))


# Type conversion 
# Type conversion is when Python automatically changes a data type behind the scenes without losing data
# implicit type conversion -- Decide automatically

a = 23
b = 15.23
sum = a+b
print(sum)
print(type(sum))      # here sum's type is automatically decided by python.

#explicit -- we are the ones who decide 

c = 21.7
print(c) #before
c=int(c)
print(c) #after
print(type(c))

#taking input 

name = input("What is your name: ")
print("Hello",name)

# Multiple inputs single line 

name,age = input("Enter your name and age: ").split()
print(name)
print(age)

#in multiple inputs if we want both of them as integers 

a,b = map(int,input("Enter 2 numbers for addition: ").split())         # map(int....) converts both of them into int
sum=a+b
print(sum)

# f-strings 

name = input("Enter your name: ")
print(f"Hello {name}")

# conditional statements 

age = 18 
if age >= 18:
    print("You can drive")

else:
    print("You cant drive")


# using logical operators and conditional loops 

age = 19
has_license = True

if age >= 18 and has_license:
    print("You can drive")
else:
    print("You cant drive")


# Looooooooooooooooooooopppppppssssss

for i in range(5):
    print("Hello Dips!")


for i in range(1,11):
    print(i)

# range(start, stop, step)

#  print table 

num = int(input("Enter the number: "))
for i in range(1,11):
    print(f"{num}X{i}={num*i}")



# iterating though strings 

name = "Dipesh"
for i in name:
    print(i)

# Count vowels in your name

vowels = ["a","e","i","o","u"]
count = 0
name = input("Enter your name: ")
for character in name.lower():
    if character in vowels:
        count = count+1

print(f"{name} has {count} vowels in their name.")

# While loops 

number = 1
while number <= 5:
    print(number)
    number = number + 1

# password sim

correct_password = "Dipesh@23"

password = input("Enter the password: ")
while password!=correct_password:
    print("Incorrect password try again!")
    password = input("Enter the password: ")

print("Correct password! welcome user!")



# reverse number 

number = int(input("Enter number: "))

reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse*10 + digit
    number = number // 10

print(f"Reversed number is: {reverse}")


# nested loops 

for i in range(4):
    for j in range(5):
        print(i,j)


# tables using nested loops 

for i in range(1,6):
    print(f"Table of {i}")

    for j in range(1,11):
        print(F"{i}X{j}={i*j}")

    print()


# Strings

name = "Dipesh"

print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])

print("Reverse")

print(name[-1])
print(name[-2])
print(name[-3])
print(name[-4])
print(name[-5])
print(name[-6])

# String slicing
# string[start:stop:step]

print("Now string Slicing")

print(name[0:3])  # only first three 3 will get print 
print(name[1:]) # from second character till the last 
print(name[:4]) # from the start till 3rd index
print(name[:])  # full word will get print 

# reverse a string with string slicing method 

print("reverse a string with string slicing method")
print(name[::-1])

# String Concatenation

first_name = "Dipesh"
last_name = "Wadhwani"

full_name = first_name + " " + last_name

print(full_name)

# String repitition

word = "Dips"
print(word * 3)


# length of string 

name = "Dipesh"
print(len(name))


# Palindrome

word = input("Enter the word: ")

reversed_word = word[::-1]

if word.lower() == reversed_word.lower():
    print("Palindrome")

else:
    print("Not Palindrome")

# Changing case of strings 
# upper()

text = "hello everyone"
print(text.upper())

text = "HELLO EVERYONE"
print(text.lower())

text = "python programming language"
print(text.title())

text = "PyThOn"
print(text.swapcase())

# If there is any spaces or anything so we use strip() to remove blank spaces

email = "           dipeshwadhwani59@gmail.com           "
print(email.strip())

# there is also "lstrip" and "rstrip"  in lstrip spaces are removed from the left and same for the rstrip

# strip chars 
text = "www.python.com"

print(text.strip("w.com"))
#This removes any matching characters from both ends, not the exact substring "w.com".


# Replacing texts 

text = "I love mango"

new_text = text.replace("mango","strawberry")

print(new_text)



# Split 
# This is one of the most important methods for backend development and data processing.

data = "Dipesh,20,Pune,Python"

result = data.split(",")

print(result)


# second example with white spaces 

text = "Python is very powerful"

words = text.split()

print(words)

# like there is split , there is join() which converts list of strings in strings

languages = ["Python", "Java", "C++"]

result = ", ".join(languages)

print(result)

# count() -- Counts how many times a substring appears.

text = "python is easy and python is powerful"

print(text.count("python"))

# Lists - Lists are ordered and they are mutable

marks = [95,98,59,85,65]
print(marks)

#mutable 
fruits = ["Apple","Banana","Mango"]
fruits[1] = "Orange"
print(fruits)

#It allows different data 
student = ["Dipesh",19,85.5,True]
print(student)

#nested data

students = [
    ["rahul",85],
    ["Amit",98],
    ["Rohan",90]    
]
print(students)


# Using list constructor 

numbers = list((10,20,30))
print(numbers)

# Converting string into list 

name = "Python"
letters = list(name)
print(letters)     # output will be ['P', 'y', 't', 'h', 'o', 'n']

fruits = ["Apple","Banana","Mango","Strawberry"]
print(fruits[0])
print(fruits[2])
print(fruits[3])
print(fruits[-1])

# finding the length of list 
fruits = ["Apple","Banana","Mango","Strawberry"]
print(len(fruits))

# if you want to add an element in the list so use append

fruits = ["Apple","Banana","Mango","Strawberry"]
fruits.append("orange")
print(fruits)

# if you want to add at specefic index then use insert()

fruits = ["Apple","Banana"]
fruits.insert(1,"Orange")
print(fruits)

# extend() - Adds multiple elements from another iterable to the end of the list.

numbers = [10,20,30]
numbers.extend([40,50,60])
print(numbers)

# difference between append and extend 

a = [10, 20]
a.append([30, 40])

print(a)   # output -> [10, 20, [30, 40]]

# now the extend one 
b = [10, 20]
b.extend([30, 40])

print(b)    # output -> [10, 20, 30, 40]

# remove element 

numbers = [10, 20, 30, 40]

numbers.remove(20)

print(numbers)

# remove(value)        	Removes a matching value
#pop(index)          	Removes and returns an element
#del	                    Deletes using index or slice
#clear()	                Removes everything


# Searching in the list

students = ["a","b","c","d"]

if "a" in students:
    print("Student found!")
else:
    print("Student not found!")

# index() – Returns the index of the first occurrence.

numbers = [10, 20, 30, 20]

print(numbers.index(20))

# count() – Counts how many times a value appears.

numbers = [10, 20, 30, 20, 20]

print(numbers.count(20))

# sort() Sorts the original list.

numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)

# sorted() - Returns a new sorted list without modifying the original.

numbers = [50, 10, 40, 20, 30]

new_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", new_numbers)

# reverse - 

numbers = [10, 20, 30, 40]

numbers.reverse()

print(numbers)

# Tuples - Tuples is immutable  (Everything same as lists just tuple is immutable)

student = ("Rahul", 19, 85.5, "Computer Science")

print(student)

# Set - unordered collection , does not allow duplicate elements , it is mutable 

numbers = {10, 20, 30, 20, 10}

print(numbers)  # result - {10, 20, 30}

# Normal set
numbers = {10, 20, 30}

# Empty set
empty = set()

# Converting a list into a set
values = set([10, 20, 20, 30])

print(numbers)
print(empty)
print(values)

# next example

name = {"dips","kush","mona"}
# add element
name.add("harsha")


#add() adds one element.
#update() adds multiple elements.
#remove() raises an error if the element doesn't exist.
#discard() doesn't raise an error if it doesn't exist.
#clear() empties the set.

# Union A|B - All unique elements from both of the sets 
# Intersection A&B - Common elements 
# Difference A-B -> Elements in A but not in B
# Symmetric difference A^B -> Elements that are not common on both of the sets

A = {10,20,30,40}
B = {30,40,50,60}

print("Union:- ",A.union(B))
print("Intersection:- ",A.intersection(B))
print("Difference:- ",A.difference(B))
print("Symmetric Difference:- ",A.symmetric_difference(B))

# Dictionary holds data in key - value pairs.

students = {
    "name" : "Dipesh",
    "Age" : 19,
    "City" : "Pune"
}

print(students["name"])
print(students.get("name"))
# Difference between get and normal is that if the value is not present in the dictionary then "None" will be shown and normal one will show "key error"

students["gf"] = "Mona" # adding new key

print(students)

# add multiple vsalues - >  
students.update({"age": 22, "course": "BSc"})

# Functions :- Block of statements that perform specefic task.

# 1st method
def sum(a,b):
    return a+b

q1 = sum(6,5)
print(q1)

# 2nd method 
def cal_sum(a,b):
    sum=a+b
    print(sum)

sum(2,3)

# built in functions -- already written in python - eg. print(),if else etc
# user defined functions -- user defines the meaning -- eg cal_sum, sum, avg etc

# default parameters - if no value is passed then it will default take the value which we programmers has set so that no error should comw 

def prod(a=0,b=0):     # 0 and 0 is default value
    product=a*b
    print(f"The product of {a}, and {b} is {product}")

prod(2,3)

#Recursion - When function calls itself repeatedly

# print backwards
def show(n):
    if(n==0):      # This is the base case 
        return 
    print(n)
    show(n-1)   # here function show() is calling itself

show(10)

# Factorial 

def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n * fact(n-1)
    

print(fact(4))


# use recursion and calculate sum of first n natural numbers 

def cal_sum(n):
    if (n==0):
        return 0
    return cal_sum(n-1)+n

sum = cal_sum(5)
print(sum)

# use recursion to print all elements in the list 

def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

cars = ["Rolls-Royce","Bentley","Mercedes","Ferrari","Lamborghini","BMW"]
print_list(cars)


# File input output 
# Python can be used to perform operations on a file. (REad,Write data)

# Open and Close file 

# f = open("file_name","mode")
# data = f.read()
# f.close()
# mode ---> r: read mode , w: write mode
# modes :-  'r': read, 'w': write, 'x':create a new file and open it for writing, 'a': open for writing appending to the end of the file if it exists, 'b': binary mode, 't': text mode 

# methods :- 1. read(): reads the eentire file, 2. readline(): read one line, 3. readlines(): returns lines as list, 4. write(): writes content, 5. close(): closes the file 

# Writing into a file.
with open("practice_file.txt","w") as file:
    file.write("Hello Dipesh!\n")
    file.write("You are the greatest!")

# reading the file

with open("practice_file.txt","r") as file:
    content = file.read()
    print(content)



# OOPs -> Object Oriented Programming

# class - blueprint 
# object - instance of class
# attribute - variable inside class and object
# method - function inside a class
# constructor - initializes an object
# self - refers to the current object

# creating class and objects 

class Employee:
    def __init__(self,name,age,salary):
        self.name = name
        self.age = age
        self.salary = salary

    def disp(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Salary: ",self.salary)

#objects 
emp1 = Employee("Dipesh",19,1000000)
emp2 = Employee("Mona",18,1000000)

emp1.disp()
emp2.disp()

# Bank system with oop

class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance = self.balance + amount
        print("Anmount deposited: ", amount)

    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount withdrawn: ",amount)
        else:
            print("Insufficient balance!")

    def show_balance(self):
        print("Current balance: ",self.balance)


account = BankAccount("Dipesh",50000)

account.deposit(50000)
account.show_balance()

print("-----------------------------")

account = BankAccount("Mona",50000)

account.withdraw(50000)
account.show_balance()

# There are 4 pillars of OOPs 
# 1. Encapsulation - Protecting data 
# 2. Inheritance - Reusing code 
# 3. Polymorphism - Same method, different behaviour
# 4. Abstraction - Hiding complicated details 

# 1. Encapsulation : Encapsulation means keeping data and the functions that work with that data inside one class, and controlling how that data is changed.


class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Money deposited!")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance!")

        elif amount <= 0:
            print("Invalid amount!")

        else:
            self.__balance -= amount
            print("Money withdrawn!")

    def show_balance(self):
        print("Balance:", self.__balance)


account = BankAccount(50000)

account.deposit(10000)
account.withdraw(5000)
account.show_balance()


# 2. Inheritance - Reusing code 
# Inheritance means one class can use the variables and methods of another class.

# Parent class: The class whose functionality is inherited.
# Child class: The class that inherits that functionality.


class Employee:

    def show_details(self):
        print("I am an employee")

    def work(self):
        print("I am working")


class Developer(Employee):

    def write_code(self):
        print("I write Python code")


dev = Developer()


dev.show_details()
dev.work()
dev.write_code()

# super()
# The child class needs its own additional information, but it also needs the parent's information.
# Instead of repeating the parent's initialization code, use super().

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class developer(Employee):
    def __init__(self,name,salary,language):
        super().__init__(name,salary)
        self.language=language

    def show_details(self):
        print("Name: ",self.name)
        print("Salary",self.salary)
        print("Language",self.language)

dev = Developer("Dipesh",10000000,"Python")
dev.show_details()


# Polymorphism - Same method , different behaviour 
# Polymorphism means the same method or interface can behave differently depending on the object using it.


class Dog:

    def sound(self):
        print("Dog barks")


class Cat:

    def sound(self):
        print("Cat meows")


class Cow:

    def sound(self):
        print("Cow moos")


dog = Dog()
cat = Cat()
cow = Cow()

dog.sound()
cat.sound()
cow.sound()


# method overriding 


class Employee:

    def work(self):
        print("Employee is working")


class Developer(Employee):

    def work(self):
        print("Developer is writing code")


class Manager(Employee):

    def work(self):
        print("Manager is managing the team")


dev = Developer()
manager = Manager()

dev.work()
manager.work()



# Abstraction - Hiding complexity
# Abstraction means showing only the necessary functionality and hiding the complicated implementation.


from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

# static method - A static method is a function inside a class that doesn't need self or cls.

class ClassName:

    @staticmethod
    def method_name():
        # code
        pass



class Calculator:

    @staticmethod
    def add(a, b):
        print("Addition:", a + b)

    @staticmethod
    def multiply(a, b):
        print("Multiplication:", a * b)


Calculator.add(10, 20)
Calculator.multiply(5, 4)


# class method - works with the class 


class Student:

    total_students = 0

    def __init__(self, name):
        self.name = name
        Student.total_students += 1

    @classmethod
    def show_total(cls):
        print("Total students:", cls.total_students)


s1 = Student("Dipesh")
s2 = Student("Mona")
s3 = Student("Rahul")

Student.show_total()
