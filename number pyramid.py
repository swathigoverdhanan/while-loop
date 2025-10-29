# Number Pyramid Generator

while True:
    rows = int(input("Enter the number of rows (negative to stop): "))

    # Stop if user enters negative number
    if rows < 0:
        print("Program stopped. Goodbye!")
        break

    print("\n🔺 Number Pyramid:\n")
    
    # Generate pyramid pattern
    for i in range(1, rows + 1):
        # Print spaces + numbers
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()  # Move to next line

    print()  # Extra line for readability
