#GROUP 3
#Phionah Najjuma
#Grace Bawuza
#Angela Namiiro
#Daphine Nakandi

# In your groups, design andd implement a python code that can be used to determine the grade input from user
# to determine the grade input from a user. Capture user's name, age, school,
# program and the subject for the grade.
# and these are the conditions:-
# anyone who has from 0 - 60, its  a pass

# from 60 - 75, its good
# from 75 - 85, is excellent
# above 85, it is exceptional

# We are creating an input for user_name
def user_name():
    user_name = input("Please enter your name: ")
    print(user_name)


user_name()

# We are creating an input for age pf the user or student
def age():
    age = int(input("Please enter your age: "))
    print(age)


age()

# We are creating an input for school where the user can enter their school name from
def school():
    school = input("Please enter your school name: ")
    print(school)


school()

# We are creating an input for program where the user can input their program they are working on
def program():
    program = input("Enter Program: ")
    print(program)


program()

# We are creating an input name for subject where the user can input their subject they are working on.
def subject():
    subject = input("Enter subject: ")
    print(subject)


subject()

# Inputting grade
grade = float(input("Enter grade "))

# Validating grade
if grade < 0 or grade > 100:
    results = "Invalid grade entered"
    
elif grade <= 60:
    results = "Pass"
    
elif grade <= 75:
    results = "good"
    
elif grade <= 85:
    results = "Excellent"
    
else:
    results = "Exceptional"
    

# Results
print("grade:", grade)
print("results:", results)
