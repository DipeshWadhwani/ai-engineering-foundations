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