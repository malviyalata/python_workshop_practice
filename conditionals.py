num1 = int(input("Enter the value of 1st number: "))
num2 = int(input("Enter the value of 2st number: "))

choice= input("Enter the operation (operations: +,-,*,/,%) :")

if choice == "+":
    sum= num1 + num2
    print("the sum of two numbers: ",sum)

elif choice == "-":
    sub= num1 - num2
    print("the sub of two numbers: ",sub)

elif choice == "*":
    mul= num1 * num2
    print("the mul of two numbers: ",mul)

elif choice == "/":
    div= num1 / num2
    print("the mul of two numbers: ",div)

elif choice == "%":
    mod= num1 % num2
    print("the mul of two numbers: ",mod)
else:
    print("Invalid Operations")

