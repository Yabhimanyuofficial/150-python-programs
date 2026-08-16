# Input two Variables
a = input("Enter the value of the first variable (a): ")
b = input("Enter the value of the second variable (b): ")

# Display the original values
print(f"Original Values: a = {a} , b = {b}")

# Swap the Values using a temporary variable
temp = a
a = b
b = temp

# Display the swapped values
print(f"Swapped values: a = {a} , b = {b} ")