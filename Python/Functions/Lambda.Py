"""

lambda:

lambda arguments : expressions/ logic

Functions vs LAmbda:

1. functions execute slow than lambda. function give output slower than lambda.

2. only small and simple logic can be implemented in lambda.

3. codes are reduced if we use lambda functions.

 

"""

#Usage of lambda functions

# function1 = lambda x : x + 20

# result = function1(5)

# print(result)

 

 

# function1 = lambda x,y : x ** 2

# result = function1(10)

# print(result)

# sum = lambda x,y : x + y

# result = sum(10,20)

# print(result)

# function1 = lambda x,y,z: x + y * z

# result = function1(10,20,2)

# print(result)

#Combination of function and lambda function :

# def multiply(n1):

#     product = lambda n2 : n1 * n2        # product = lambda n2 : 10 * n2   ->   lambda 5 : 10 * 5

#     return product

# result1 = multiply(10)    # in result1 , there is lambda function stored.

# final_result = result1(5)

# print(final_result)