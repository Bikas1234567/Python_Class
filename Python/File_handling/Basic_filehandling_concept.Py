"""

FIle Handling - using python to create, read, write, modify and delete the files.

 

 Main function of file handling:    open()   ->    open("file_path","mode")

 

 in how many ways we can open the files(Opening the files in different modes):

 

 1. "r" = reading mode

 2. "w" = writing mode

 3. "a" = append mode

 4. "x" = create mode

 

 Optional : 

 

 1. "t" = in text mode

 2. "b" = in binary mode

 

'with' statement

"""

# f = open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test.txt", "r")

# print(f.read())

# f.close()

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test.txt", "r") as f:

#     print(f.read())   # read() is used when all the contents inside the file is need to be accessed at once.

    

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test.txt", "r") as f:

#     print(f.readline())    #readline() is used when all the contents inside the file is need to be accessed line by line.

 

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test.txt", "a") as f:

#     f.write("Hi")

 

# with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test1.txt", "x") as f:

#     f.write("Hi")

# import os

# os.remove("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test1.txt")

# if os.path.exists("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test1.txt"):

#     os.remove("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/test1.txt")

# else:

#     print("File not found")