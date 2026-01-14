# class Mathss:

    

#     name = "Ram"      

    

#     def show(self):    

#         print("Hi, I am student.")

# obj1 = Mathss()

# print(obj1.name)

# obj1.show()

 

# class Student:

    

#     # "id" = "S001"    #These are class's properties

#     # "name" = "Ram"

#     # "marks" = 68

    

#     def __init__(self,id,name,marks):   # init method helps to create the properties of an object, init method execute automatically when the classs is called, we dont need to call init method manually

        

#         self.id = id     # these are object's properties

#         self.name = name

#         self.marks = marks

        

    

# s1 = Student("S001","ram",68)      #this is a way to set the properties od an object

# s2 = Student("S002","shyam",98)

# print(s1.name , s1.id , s1.marks)

# print(s2.name , s2.id , s2.marks)

 

 

# class Student:

    

#     # "id" = "S001"

#     # "name" = "Ram"

#     # "marks" = 68

    

#     def __init__(self,id,name,marks):   # init method helps to create the properties of an object, init method execute automatically when the classs is called, we dont need to call init method manually

        

#         self.id = id

#         self.name = name

#         self.marks = marks

        

#     def show_details(self):  # self parameter - it helps to recognize the objects(kun object le call gareko bhnera information dinxa), (jun objects le call garxa, tyo object ko properties ko access dinxa)

#         print(self.id)

        # print(self.name)

        

    

# s1 = Student("S001","ram",68)

# s2 = Student("S002","shyam",98)

# s2.show_details()

 

 

#Manipulating the objects properties

class Student:

    

    # "id" = "S001"

    # "name" = "Ram"

    # "marks" = 68

    

    def __init__(self,id,name,marks):   # init method helps to create the properties of an object, init method execute automatically when the classs is called, we dont need to call init method manually

        

        self.id = id

        self.name = name

        self.marks = marks

        

    def show_details(self):

        print(self.id)

        print(self.name)

        print(self.marks)

        

s1 = Student("S001","ram",68)

s2 = Student("S002","shyam",98)

# s1.show_details()

# s1.name = "hari"      #changing the properties of object

# s1.show_details()

 

#adding the properties of objects

# s1.age = 21

# s1.contact = 9890848

# print(s1.age)

# print(s1.contact)