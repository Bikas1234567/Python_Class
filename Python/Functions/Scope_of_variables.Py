"""

Scope of variables:

LEGB :

Local variable: any variables that are defined inside the function

Enclosing Variable: any varaiable that are defiend in outer function and can be accessed in inner function

Global Varaible: any variable that are defined outside the function, ie. defined globally

Built-in VAriable: any variables that are used inside built-in function

"""

#GLobal Variable and local variable

# x = "Ram"

# def function1():

#     print(x)

# function1()

# print(x)

 

#Enclosing Variable

# def outer_function():

#     x = "Ram"

#     def inner_function():

#         print(x)

#     inner_function()

# outer_function()

 

# BUilt-in variable

# x = "Ram"

# result = len(x)

# print(result)

 

#Global keyword:

# x = "Ram"

# def function1():

#     global x

#     x = "Shyam"

#     print(x)

# function1()

# print(x)



