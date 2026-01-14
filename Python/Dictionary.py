# car = {

    

#     "brand" : "toyota",

#     "color" : "black",

#     "model" : 2025,

#     "price" : 2000000

    

#     }

#print(car)

 

# Accessing the data from dictionary in various ways

# print(car["color"])  # pass the key and get the stored values on that key

# result= car.get("brand")  # pass the key and get the stored values on that key

# result = car.keys()  # access all the keys of dictionary

# result = car.values()  # access all the values of dictionary

# result = car.items()  # it assumes one pair of key and value as a single item

# print(result)

# car = {

    

#     "brand" : "toyota",

#     "color" : ["black","white","red"],

#     "model" : 2025,

#     "price" : 2000000

    

#     }

 

# Changing the data inside the dictionary

 

# car["brand"] = ["tesla", "toyota"]

# car["color"] = "brown"

# car["enginetype"] = "electric"

# car.update({"brand" : "ford"}) # it changes the values of given key using update method

# car.update({"enginetype": "electric"}) # it adds the key value pair

# print(car)

# Removing the data from dictionary:

# car = {

    

#     "brand" : "toyota",

#     "color" : ["black","white","red"],

#     "model" : 2025,

#     "price" : 2000000

    

#     }

# car.popitem() # removes the last entered data from the dictionary

# car.pop("color")  # remove the key and value pair of given key

# del car   #delete whote data with its variable

# del car["brand"]   # delete the specified key and values

# car.clear()    # clear all the stored data inside the dictionary

# print(car)





