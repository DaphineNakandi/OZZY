# loops are a mechanism of how to instruct a computer to repeatedly{iterate}
# perform something until a certain condition is met and it's false.
for number in range(10):
    print(number)
    # picking values from the above list
    my_list = [10, 20, 40, 50, 60]
for item in my_list:
    print(item)

for number in range(20):
    if number % 2 == 0:
        print(number)

for number in range(20):
    if number % 2 != 0:
        print(number)
