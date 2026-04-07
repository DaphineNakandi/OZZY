# Datatypes are categories of values that we store in the memory
# 1 numeric e.g int, float, complex
#2 String
# 3 Sequence e.g list, tuple and range
# 4 Mapping datatype e.g dictionary
# 5 Boolean
# 6 Set
my_num = 200
#Integers{int} are whole numbers from zero to any number
print(type(my_num))
# A float is any number with a decimal point e.g 0.0
my_num = 200.0
print(type(my_num))
# let my_num = 200; or var my_num = 200; if its for c language, you would say int my_num = 200;
# complex number
num1 = 2+3j
# string
#A string is a collection of characters e.g our names, any values in quotes is called a string
#variable name
name= "Candy"
my_num = 200
# the process of creating a variable is called Declaration
# the process of giving a value to a variable is called initializing or assignment
# we declacre and initialize at the same time
# sequence datatype
#A list
# a list is identified by square brackets
numbers = [] 
numbers2 = [5, 10, 15]
print(name)
print(type(numbers2))
print(numbers2)
print(numbers2[0])
print(numbers2[2])
print(numbers2[-1])
print(numbers2[1] + numbers2[-1])
my_stuff = ["Ozzy", 10,20,[40,60]]
print(my_stuff[3][0])
print(my_stuff[-1][-2])
animals = ["cat","dog",["fish","shark",["rat","duck",["donkey"]]]]
print(animals[2][2][0])
print(animals[-1][-1][-2])

#lists continued
my_stuff.append(1000)
print(my_stuff)
my_stuff.pop()
print(my_stuff)

#tuple(datatype)
#is like a list it takes on values of any kind
#tuples are mutable
#identified by a pair of parensesis
my_tuple = (1,3,7,9,5)
print(my_tuple[4])
# my_tuple.append(tuples cannot be appended)

#Mapping is a collection of values that are identified by their own keys or custom keys e.g
#dictionary
car = {"name":"RangeRover","model":"2026","color":"Burgundy"}
print(car.keys())
print(car.values())
#below, we are updating our dictionary using a different value but with the same key
car["name"] ="G Wagon"
#below am accessin all values in a dictionary
print(car.values())
print(car["model"])
#A set is unordered unique value and it is also mutable
my_things ={10,20,20,10,20}
print(my_things)
my_things.add(50)
print(my_things)
my_things.discard(10)
print(my_things)
set1 = {1,2,3,4}
set2 ={3,4,5,6}
#intersection
print(set1 & set2)
#union of sets
print(set1 | set2)
#symmetric difference
print(set1 - set2)
#asymmetric union
print(set1 ^ set2)