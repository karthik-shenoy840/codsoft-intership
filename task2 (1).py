print("+======Simple Calculator=====+")
print("1. ADDITION")
print("2. SUBTRACTION")
print("3. MULTIPLICATION")
print("4. Division")
choice = int(input("Enter your choice:"))
if(choice in [1,2,3,4]):
  num1 = int(input("Enter First Number:"))
  num2 = int(input("Enter Second Number:"))

  if choice == 1:
    Addition = num1 + num2
    print("Result:",Addition)
  elif choice == 2:
    Subtraction = num1 - num2
    print("Result:",Subtraction)
  elif choice == 3:
    Multiplication = num1 * num2
    print("Result:",Multiplication)
  elif choice == 4:
    Division = num1 // num2
    print("Result:",Division)
else:
  print("Invalid Choice")