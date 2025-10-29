# Triangle Pattern Generator

# Get input from user
num = int(input("Enter the number of rows for the triangle: "))

print("\nTriangle Pattern:\n")

# Loop to generate the pattern
for i in range(1, num + 1):
    print("*" * i)
