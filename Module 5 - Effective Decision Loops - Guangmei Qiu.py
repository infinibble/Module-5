

#This program allows a user to continually enter numbers until the user enters 0,
#then display the sum of the numbers entered.


#Initialize variables
total = 0
numbers = []

#Ask users to enter the first number
num = int(input("Please enter a number(0 to quit): "))

#Use loop to let users enter as many numbers as they want until they enter 0
while num != 0:
    numbers.append(num)
    num = int(input("Please enter another number(0 to quit): "))



#Output these numbers users entered and calculate the sum
numbers_size = len(numbers)
if numbers_size < 1:
    print("You didn't enter any number!")

elif numbers_size == 1:
    print(f"You entered only {numbers_size} number,")
    print(f"this numbers is {numbers[0]}")

else:
    print(f"You entered {numbers_size} numbers as follows:")
    for i in numbers:
        print(i)
        total = total + i
    print(f"and the sum of these numbers is {total}")