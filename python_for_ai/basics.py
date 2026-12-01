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

