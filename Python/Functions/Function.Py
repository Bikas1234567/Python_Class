# def sum1(a,b):

#     result = a+b

#     return result

    

# sum_result = sum(3,5)

# print(sum_result)

""" 

Uses of function:

1. codes are reduced if function is used

2. length of codes are reduced

3. codes are readable when function is used

4. functions return values

 

Rules while naming functions:

1. We can use only alphabets,numbers, _(underscore)

2. we cannot use special symbols such as #,@,%,*,&

3. We can start only from _(underscore) or alphabets, we cannot start from number

4. we cannot give space in function name.

"""

 

 

 

 

#Parameters and Arguments

# def diff(x,y): #parameter

#     result = x-y

#     print(result)

# diff(8,5)  #argument

 

 

 

#Multiple parameter and arguments

# def details(name,country,location): # multiple parameters

#     print(f"Hi, I am {name}. I am from {country}. Currently, I am living in {location}.")

    

# details("Bikas","Australia","Sydney") #multiple arguments

 

 

 

#Default parameters

# def display(name = "Human"):

#     print(f"I am {name}")

    

# display("Ram")

# display()

 

 

 

#Positional Arguments and Keyword Arguments

# def details(name,country,location): 

#     print(f"Hi, I am {name}. I am from {country}. Currently, I am living in {location}.")

    

# details("Sydney","Bikas","Australia") #Positional Argument

 

# def details(name,country,location): 

#     print(f"Hi, I am {name}. I am from {country}. Currently, I am living in {location}.")

    

# details(location = "Sydney",name = "Bikas",country = "Australia") #Keyword Argument

 

 

#Passing Dictionary as an argument:

# def student_details(student):

#     print(f"Student name is {student['name']}")

#     print(f"Student id is {student['id']}")

#     print(f"Student marks is {student['marks']}")

    

# student = {

#     "id" : "S001",

#     "name": "Ram",

#     "marks" : 59

# }

# student_details(student)

#Passing list as an arguments

# def student_details(marks_list):

#     for i in marks_list:

#         print(i)

    

# marks = [56,78,90,29]

# student_details(marks)

 

 

 

#Args and kwargs

# def student_details(*name):  #using args to recieve multiple argument with single variable

#     for i in name:

#         print(i)

    

# student_details("Ram","shyam","Hari")

 

# def name_details(**recieving):  #using kwargs to recieve multiple keyword agruments with single varaible

    

#     return f"Hi, I am {recieving['name']}. I am from {recieving['country']}. I have done {recieving['faculty']}."

    

# result = name_details(name = "Prabin", country = "Nepal", faculty = "Bsc CSIT")

# print(result)

