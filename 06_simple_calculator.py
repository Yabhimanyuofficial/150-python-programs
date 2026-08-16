print("Simple Calculator")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Division")

choice = input("Enter choice (1/2/3/4): ")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

if choice == '1':
    sum_result = num1 + num2
    print(f"Sum: {num1} + {num2} = {sum_result}")

elif choice == '2':
    subtract_result = num1 - num2
    print(f"Subtract: {num1} - {num2} = {subtract_result}")

elif choice == '3':
    multiply_result = num1 * num2
    print(f"Multiply: {num1} x {num2} = {multiply_result}")

elif choice == '4':
    if num2 != 0:
        division_result = num1 / num2
        print(f"Division: {num1} / {num2} = {division_result}")
    else:
        print("Cannot divide by zero")

else:
    print("Please select correct choice:")
