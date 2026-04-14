num1 = int(input("Enter the value Fisrt: "))
num2 = int(input("Enter the value Second: "))

addition = num1 + num2
subtraction = num1 - num2
multiple = num1 * num2
divide = num1 / num2

choice = input("What operation need? (addition/subtraction/multiple/divide): ")

if choice == "addition":
    print(addition)

elif choice == "subtraction":
    print(subtraction)

elif choice == "multiple":
    print(multiple)

elif choice == "divide":
    print(divide)

else:
    print("Invalid choice")
