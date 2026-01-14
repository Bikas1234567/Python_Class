"""

List : ordered, changeable, allows duplicate data to be stored, syntax - [], slower to access data , less secure to store data

Tuples : ordered, unchangeable , allows duplicate data to be stored, syntax - () , faster to access data, secured to store data

Sets : unordered, unchangeable, doesn't allow duplicate data to be stored,  syntax - {}

Dictionary: 

   

"""

# name = ("ram", "shyam", "ram")

# name.append("Hari")

# name.remove("shyam")

# print(name)

 

# 1. changing tuples into list, then apply changes, then change back to tuples

# name = ("ram", "shyam", "ram")

# new_name = list(name)

# new_name.append("Hari")

# new_name2 = tuple(new_name)

# print(new_name2)

# name = ("ram", "shyam", "ram")

# new_name = list(name)

# new_name.remove("ram")

# new_name2 = tuple(new_name)

# print(new_name2)

 

 

# 2. adding tuples to tuples

# name = ("ram", "shyam", "ram")

# surname = ("sharma", "gupta")

# name = name + surname 

# print(name)

 

 

# using del keyword to delete whole tuple

# name = ("ram", "shyam", "ram")

# surname = ("sharma", "gupta")

# del surname     

# print(name)

# print(surname)

 

# Unpacking - accessing the data inside the tuples, and poping them out using the tuple's variable

# name = ("Bikash", "ram", "shyam")

# (name1,name2,name3) = name

# print(name1)

# print(name2)

# print(name3)

# unpacking using astrick symbol (*)

# name = ("Bikash", "ram", "shyam", "ram", "Hari")

# (*name1,name2,name3) = name

# print(name1)

# print(name2)

# print(name3)

 

# Replication of data inside the tuples

# name = ("Bikash", "ram")

# new_name = name * 3

# print(new_name)