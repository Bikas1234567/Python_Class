# this project uses class and objects concepts

# this project uses file handling

# this project uses error handling

# and other basic concepts like functions, operators, loops,etc

# Movie Names Collector:

class Playlist:

    

    def __init__(self,playlist_name):

        

        self.playlist_name = playlist_name

        self.movie_list = []

        self.file_path = "C:/Users/sigde/OneDrive/Desktop/Python_Special_class/File_Handling/movies.txt"

        self.load_movies()

       

       

    def load_movies(self):    # to load movies names from "movies_names.txt" file, and store in the list named as "movie_list"

        

        try:

            with open(self.file_path,"r") as f:

                for name in f:

                    self.movie_list.append(name.strip())

                    

        except FileNotFoundError:

            print("Your file is not found")

    

    def save_movie(self):   # it writes the movies names in the file named as "movies_names.txt"

        

        with open(self.file_path, "w") as f:

            for name in self.movie_list:

                f.write(name + "\n")

    

    def add_movies(self,movies):

        

        self.movie_list.append(movies)

        self.save_movie()

        print(f"{movies} is added sucessfully.")

        

    def remove_movies(self,movies):

        

        self.movie_list.remove(movies)

        self.save_movie()

        print(f"{movies} is deleted sucessfully.")

        

    def show_movies(self):

        

        print("Your all movies list:")

        count = 1

        for i in self.movie_list:

            print(count,". ",i )

            count = count + 1

 

obj1 = Playlist("PLaylist1")

while True:

    

    print("Your available options:")

    print("1. Add Movies")

    print("2. Remove Movies")

    print("3. Show All Movies")

    print("4. Exit")

    choice = int(input("Enter your choice:"))

    

    if choice == 1:

        movie = input("Enter movies name:")

        obj1.add_movies(movie)

        

    elif choice == 2:

        movie = input("Enter movies name:")

        obj1.remove_movies(movie)

        

    elif choice == 3:

        obj1.show_movies()

        

    elif choice == 4:

        print("Exiting...")

        break

    

    else:

        print("Invalid Choice.")