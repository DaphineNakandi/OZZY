#An operator is a symbol/character/a word that tells a computer what to do with a value
#a value to a boda bodaman is an operant to a programmer
#An operant what an operator works upon eg any value
#A value is a memory space that stores an operant
#Operators are symbols characters or words that stores an
#we have 6 categories of operators ie arithmetic operators
# (mathematical operators,
# assignment operators,
# comparison operators
#logical operators
#special operators
#bitwise operators)
#additional
num1, num2 = 10, 20
print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
#floor division two forward slashes, gives whole numbers
print(num1 // num2)
print(num1 ** num2)#exponenential operator/power
#percentage/ modulo takes on the remainder after division
print(num1 % num2)#remainder
#assignment operators
#used to give a value or store value in a memory
name = "Daphine"
#additional assignment
num1 += 2 #num1 = num1 + 2
#  the recent value of num1 and add the 2
print(num1)
num1 -= 2
print(num1)
num1 *= 2
print(num1)
num1 /= 2 #
#comparison operator equal to==
print(num1 == num2)
# !
print(num1 != num2) #confirming yes {not equal to}
print(num1 > num2)
print(num1 < num2)
print(num1 >= num2)
print(num1 <= num2)
#logical operators
print((num1 < num2) and (num2 > num1))
print((num1 > num2) or (num2 > num1))
print(not True)
print(not False)
#Special operators(identity & membership operators)
# identity operators , there is "is" and "is not"
print(num1 is not num2)# result into a boolean
print(num1 is num2)
#Membership(in and is not in)
name = "Daphine"
print("l" in name)
print("x" not in name)