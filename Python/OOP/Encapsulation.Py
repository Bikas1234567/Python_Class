# # private property: 

# class User :

    

#     def __init__(self,username,password):

        

#         self.username = username

#         self.__password = password      # private property

        

# user1 = User("shyam","shyam@2025")

# print(user1.username)

# print(user1.__password)    # is such way, we cannot access the private property

 

 

 

 

 

class User :

    

    def __init__(self,username,password):

        

        self.username = username

        self.__password = password     

        

    def access_private(self):

        user = self.username

        result = self.__password

        return user + result

         

user1 = User("shyam","shyam@2025")

print(user1.access_private())