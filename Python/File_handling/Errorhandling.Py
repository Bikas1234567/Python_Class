try:

    with open("C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/movies.txt","r") as f:

        print(f.read())

        

except FileNotFoundError:

    print("File not found")

    

    

print("Hi I am prabin")