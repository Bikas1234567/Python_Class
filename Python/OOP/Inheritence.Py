# class User :

    

#     def __init__(self,firstname,surname):

        

#         self.firstname = firstname

#         self.surname = surname 

        

#     def show_details(self): 

#         print(f" Hi I am {self.firstname} {self.surname}")

    

    

# class Student(User):

    

#      pass

 

# s1 = Student("Prabin","Sigdel")

# s1.show_details()

 

 

 

# init method in child class:

# class User :      #Parent class

    

#     def __init__(self,firstname,surname):

        

#         self.firstname = firstname

#         self.surname = surname 

        

#     def show_details(self): 

#         print(f" Hi I am {self.firstname} {self.surname}")

    

    

# class Student(User):   #Child class

    

#     def __init__(self,firstname,surname):

#         User.__init__(self,firstname,surname)     # this init method is inherited from its parent class (User).

#         # super().__init__(self,firstname,surname)

        

# s2 = Student("Ram","Sharma")

# s2.show_details()

 

# class User :      #Parent class

    

#     def __init__(self,firstname,surname):

        

#         self.firstname = firstname

#         self.surname = surname 

        

#     def show_details(self): 

#         print(f" Hi I am {self.firstname} {self.surname}")

    

    

# class Student(User):   #Child class

    

#     def __init__(self,firstname,surname,symbol_num,contact):

#         User.__init__(self,firstname,surname)     # this init method is inherited from its parent class (User).

#         self.symbol_num = symbol_num

#         self.contact = contact

        

#     def message(self):

#         print(f"Congratulation! Mr. {self.firstname} {self.surname}. Your symbol number is {self.symbol_num} and you contact number is {self.contact}. YOu have passed the test.")

        

        

        

        

# s2 = Student("Ram","Sharma",3858384,980756364)

# s2.show_details()

# s2.message()