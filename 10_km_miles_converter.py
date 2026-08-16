print("Distance Converter")
print("1.Kilometer to Miles")
print("2.Miles to Kilometer")

choice = input("Enter choice (1/2): ")

if choice == '1':
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print(f"Distance in miles: {miles}")

elif choice == '2':
    miles = float(input("Enter distance in miles: "))
    km = miles * 1.60934
    print(f"Distance in kilometers: {km}")

else:
    print("Invalid choice")