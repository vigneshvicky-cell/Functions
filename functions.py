#built-in Function
""""built in function is predifined functions 
in python """

print("Wellcome,Vignesh")

#asking input from users while using functions:
"""User define function is you using the(def)
key value and run it then if you will run the 
code repitely you use the user defin function"""
#Simple function
def v():
    name=input("Enter your name:")
    print("Welcome",name)
v()
#Function with Parameters
def s(name):
    print("Vanakam",name)
s("Vignesh") 
#Function with Return value
def add(a,b):
    return a+b
result=add(10,20)
print(result)
#Multiple call
def square(num):
    return num*num
print(square(5))
print(square(10))
print(square(15))
#Lambada Function 
"""Lambada Function is a smallname 
single line Functions (lambda arguments:expression)"""
"""Examle ku na oru noramal function vs lambda 
Function nadathuren """
def sum(Y):
    return Y*Y                       #ethu normal Function 
print(sum(5))
#Lambada  Function
Square=lambda X:X*X
print(Square(5))
#lambada use pani Even or odd podalam
Even=lambda X:X% 2==0
print(Even(10))
print(Even(7))
""""""