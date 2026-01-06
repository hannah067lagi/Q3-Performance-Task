num = input("Enter a non-negative integer to calculate its factorial: ")

if not num.isdigit():
    print("Invalid input! Please enter a whole number 0 or greater.")
else:
    num = int(num)
    factorial = 1
    print(f"Calculating the factorial of {num} step by step:")
    
    for i in range(1, num + 1):
        factorial *= i
        print(f"{i}! = {factorial}")  # Shows intermediate factorial steps
    
    print(f"\nThe factorial of {num} is: {factorial}")
