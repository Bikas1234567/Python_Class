# Looping through dictionary
# car = {

# "brand" : "toyota",
# "color" : ["black","white","red"],
# "model" : 2025,
# "price" : 2000000

# }

# for i in car:
# print(i) # it prints all the stored keys in the dictionary

# for i in car.keys():
# print(i) # it prints all the stored keys in the dictionary using keys() method



# for i in car:
# print(car[i]) # it prints all the stored values in the dictionary using keys

# for i in car.values():
# print(i) # it prints all the stored values in the dictionary using values() method



# for i in car.items():
# print(i) # it prints all the stored items in the dictionary using items() method

# for i,j in car.items():
# print(i,j) # it prints all the stored items in the dictionary by unpacking the items into two variables



#Nested Dictionary

# car1 = {
# "brand" : "toyota",
# "color" : "black",
# "model" : 2025
# }

# car2 = {
# "brand" : "honda",
# "color" : "white",
# "model" : 2024
# }

# car3 = {
# "brand" : "ford",
# "color" : "red",
# "model" : 2023
# }

# # Nested dictionary to store multiple dictionaries inside a single dictionary
# cars = {
# "car1st" : car1,
# "car2nd" : car2,
# "car3rd" : car3
# }
# print(cars) # prints the whole nested dictionary




# NEsted dictionary directly
cars = {
"car1" :{"brand" : "toyota",
"color" : "black",
"model" : 2023
},
"car2" :{"brand" : "honda",
"color" : "white",
"model" : 2024
},
"car3" :{"brand" : "ford",
"color" : "red",
"model" : 2025
}

}

print(cars)

