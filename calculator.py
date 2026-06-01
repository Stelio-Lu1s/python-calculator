print("Welcome!")
n1 = int(input("Enter the first number: "))
n2 = int(input("Enter the second number: "))
print("+,-,*,/")
op = input("Enter one of the operator: ")

if op == "+":
    result = n1 + n2
    print(f"The sum of {n1}+{n2}={result}")

elif op == "-":
    result = n1 - n2
    print(f"The difference between {n1} and {n2} = {result}")

elif op == "*":
    result = n1 * n2
    print(f"The product is {result}")

elif op == "/":
    if n2 == 0:
        print("Cannot divide by 0")
    else:
        result = n1 / n2
        print(f"The division is {result}")

else:
    print("Choose a valid operator")