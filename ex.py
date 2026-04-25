# 🐍 My First Python Project - Simple Calculator
# Made by: [Your Name]
# This program adds, subtracts, multiplies and divides two numbers!

print("Welcome to My Calculator! 🎉")
print("--------------------------------")

# Ask the user for two numbers
number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

# Ask what operation they want
print("\nWhat do you want to do?")
print("1. Add (+)")
print("2. Subtract (-)")
print("3. Multiply (*)")
print("4. Divide (/)")

choice = input("\nEnter your choice (1/2/3/4): ")

# Do the math based on the choice!
if choice == "1":
    result = number1 + number2
    print(f"\n{number1} + {number2} = {result} ✅")

elif choice == "2":
    result = number1 - number2
    print(f"\n{number1} - {number2} = {result} ✅")

elif choice == "3":
    result = number1 * number2
    print(f"\n{number1} * {number2} = {result} ✅")

elif choice == "4":
    # Can't divide by zero! 🚫
    if number2 == 0:
        print("\nOops! You can't divide by zero! 🚫")
    else:
        result = number1 / number2
        print(f"\n{number1} / {number2} = {result} ✅")

else:
    print("\nThat's not a valid choice! Try 1, 2, 3, or 4.")

print("\nThank you for using My Calculator! Bye! 👋")