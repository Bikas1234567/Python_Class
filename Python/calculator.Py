n1= int(input("enter first number"))
n2= int(input("enter second number"))

choice= input("enter which operation to perform")   #input user choice

if choice == "+":   # this condition calculates addition
    sum= n1 + n2
    print(f"the sum of two numbers is {sum}")

elif choice == "-":  # this condition calculates substraction
    sub= n1-n2
    print(f"the substraction of two numbers is {sub}")

elif choice == "*": # this condition calculates multiplication
    mul= n1*n2
    print(f"the multplication of two numbers is {mul}")

else:     # this condition calculates division
    Div= n1/n2
    print(f"the division of two numbers is {Div}")
