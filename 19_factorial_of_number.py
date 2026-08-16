num = int(input("Enter a number: "))
factorial = 1
if num < 0:
    print("The factorial of negative number does not exist")

elif num == 0:
    print("The factorial of zero is 1")

else:
    for i in range(1, num+1):
        factorial = factorial * i
    print(f"The factorial of {num} is {factorial}")
