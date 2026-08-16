lower = int(input("Enter the lower limit: "))
upper = int(input("Enter the upper limit: "))

print(f"Prime numbers between {lower} and {upper}:")
for num in range(lower, upper+1):
    # All prime numbers are greater than 1
    if num> 1:
        for i in range (2, num):
            if num % i == 0:
                break
        else:
            print(num)
