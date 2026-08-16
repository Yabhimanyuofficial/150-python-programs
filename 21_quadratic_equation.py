import math
# Input coefficients
a = float(input("Enter coefficient of a: "))
b = float(input("Enter coefficient of b: "))
c = float(input("Enter coefficient of c: "))

# Calculate the discriminant
discriminant = b**2 - 4*a*c

# Check if the discriminant is positive , negative or zero
if discriminant > 0:
    # two real and distinct roots
    root1 = (-b + math.sqrt(discriminant))/(2*a)
    root2 = (-b - math.sqrt(discriminant))/(2*a)
    print(f"The root of the equation is {root1}")
    print(f"The root of the equation is {root2}")

elif discriminant == 0:
    # one real root (repeated)
    root = -b/(2*a)
    print(f"The root of the equation is {root}")

else:
    # Complex roots
    real_part = -b/(2*a)
    imaginary_part = math.sqrt(abs(discriminant))/(2*a)
    print(f"The root1 of the equation is {real_part} + {imaginary_part}i")
    print(f"The root2 of the equation is {real_part} - {imaginary_part}i")
