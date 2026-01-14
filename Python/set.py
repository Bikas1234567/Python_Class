
"""

List : ordered, changeable, allows duplicate data to be stored, syntax - [], slower to access data , less secure to store data

Tuples : ordered, unchangeable , allows duplicate data to be stored, syntax - () , faster to access data, secured to store data

Sets : unordered, unchangeable, doesn't allow duplicate data to be stored,  syntax - {}

Dictionary: ordered/unordered , changeable ,  doesn't allow duplicate data to be stored , syntax - {}

   

"""

# name = {"ram","hari","sita"}

#Add operation in sets using add()

# name.add("shyam")

#Add operation in sets using update()

# name.update({"gupta","sharma","yadav"}) # Adding sets to set

# name.update(["gupta","sharma","yadav"])  # Adding list to sets

# name.update(("gupta","sharma","yadav"))  # Adding tuples to sets

# print(name)

 

# removing the data from sets:

# name = {"ram","hari","sita"}

# name.remove("ram")   # remove one given data

# name.discard("ram")  # remove one given data

# name.clear()  # remove all data

# name.pop()  # Randomly delete data

# del name   # remove datas with respective variables

# print(name)

 

#Join operations in set

# list1 = {"ram","hari","sita",12,56,88,True}

# list2 = {"gupta", "sita", 56, False}

#Union operation in set:

# list3 = list1.union(list2)

# list3 = list1 | list2

# print(list3)

# name = {"ram","hari","sita"}

# surname = {"gupta","sharma","yadav"}

# name.update(surname)

# print(name)

 

#Intersection operation in set:

# list3 = list1.intersection(list2)

# list3 = list1 & list2

# print(list3)

 

#Difference operation in set:

# list1 = {"ram","hari","sita",12,56,88,True}

# list2 = {"gupta", "sita", 56, False}

# list3 = list1.difference(list2)

# print(list3)

# list3 = list1 - list2

# print(list3)

# result = list1.isdisjoint(list2)  # check if there are not any common data in given sets

# print(result)

# add

# clear

# discard

# pop 

# remove 

# update

# union 

# intersection 

# difference 

# isdisjoint