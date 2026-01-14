#Recursive functions - any function that calls itself

# def abc(n):    

#     if n == 0:

#         return

#     print(n) 

#     abc(n-1)

    

# abc(5)    

 

#Function to find factorial of given numbers

def factorial1(number):

    

   if number == 1 :

        return 1 

   else:

        fact =  number * factorial1(number - 1)

        return fact

   

result = factorial1(10) 

print(result)

# 5 * factorail(4) ->     5 * 4 * factorail(3) ->    5*4*3*factorial(2).........     ->     5*4*3*2*1