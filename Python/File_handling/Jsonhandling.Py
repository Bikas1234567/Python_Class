""" 

JSON - JavaScript Object Notation

Why we need Json Handling? Why data are stored in json format?

The data stored in json format is quick to retrieve and send, 

Python also uses Json format to send data from backend to frontend, one program to another program

We import library "json" to manipulate with json files.

"""

import json

student = {

    

    "id" : "S001",

    "name" : "Ram",

    "marks" : 56

}

subjects = ["maths", "science", "nepali"]

# print(type(student))

# print(type(subjects))

# json_student = json.dumps(student)

# print(type(json_student))

# json_subject = json.dumps(subjects)    #dumps method - it converts any type of data into json format

# print(type(json_subject))

 

# json_student = json.dumps(student)

# print(json_student)

# json_subject = json.dumps(subjects)    #dumps method - it converts any type of data into json format

# print(json_subject)

 

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/new.json","w") as f:

#     json.dump(student,f)

    

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/new.json","r") as f:

#     original = json.load(f)     # load() - it convert the data of json format into its original format

#     print(original)

#     print(type(original))