print("Temperature Converter")
print("1.Celsius to Fahrenheit")
print("2.Fahrenheit to Celsius")

choice = input("Enter choice (1/2): ")

if choice == '1':
    celsius = float(input("Enter Temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit}")

elif choice == '2':
    fahrenheit = float(input("Enter Temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"Temperature in Celsius: {celsius}")

else:
    print("Invalid choice")