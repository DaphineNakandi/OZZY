# A function is a named, block of code that performs a specific task
def add():
    num1, num2 = 20, 10
    print(num1 + num2)
    # A function will be ignored by the computer until it is being called accordingly/upon


add()


# This functionprints even numbers
def even():
    for number in range(10):
        if number % 2 == 0:
            print(number)


even()


# This function prints odd numbers
def odd():
    for number in range(10):
        if number % 2 != 0:
            print(number)


odd()
# Functions are self-contained, meaning any variable within the function can't
# be accessed outside that function.
num3 = 10


def my_stuff():
    num1, num2 = 30, 50
    print(num1 + num2 + num3)


my_stuff()


# print(num1)
# Otherwise the variables in function are private/local to only the function
# any variable tht is not within the function are globalvariables
def my_input():
    name = input("Please enter your name")
    print(name)


# we are calling the my_input function above to be executed
my_input()


def jane():
    for i in range(10):
        print(i)


jane()


# FUNCTION 2
# Categories of fuctions
# 1. user-defined /Custom functions
# these are the functions created on our own
def add():
    num1, num2 = 20, 30


add()

# 2. Predefined / Inbuilt functions
#functions that come with python so we dont need to create them, we call them upon

print()
#A function can be a static or dynamic function in each of the categories
#because they have hard coded values within themselves

#Static functions are the functions that will always give you the same exact value when you call upon them
(int), (float), (str)
 #the most typical function is the pop and append

 #Dynamic function functions that are defined and will get values during the calling of the function
def sub(num1, num2):
    #The count of parameters is the parameter list(num1, num2)
    print(num1 - num2)
    #The values to the parameters wc we give during the call of the function are called arguments and the arguments should be in line with the parameter list
sub(20,30)


def add(num1, num2):
    print(num1 + num2)
add(20,30)

def multiply(num1, num2):
    print(num1 * num2)
multiply(20,30)

#divides two numbers and prints te value
def divide(num1, num2):
    print(num1 / num2)
divide(20,30)

#dynamic functions are functions with parameters and expect arguments
#Static functions dont have functions with parameters and they dont expect arguments
