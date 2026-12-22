# What is list
# A list is collection of items in a single variable. Lists are ordered. -- Mutable(can be changed after creation of list)
# can hold different types of data types - Int, String, boolean

# Greating a list for differnt apps

recent_locations =["Home", "Airport", "Mall", "Office", "Institute"] 
fav_food =["Dosa","Chicken","Pizza", "Biriyani"]

print("Loactions are:",recent_locations)

print("Foods are in my list:",fav_food)

# List Methods 

recent_locations.append("Bus stand")
print("After append:",recent_locations)

recent_locations.insert(1, "Railway Station")
print("Recently added:",recent_locations)

recent_locations.remove("Mall")
print("After removing the value:", recent_locations)

recent_locations.pop()
print("After applying pop - last value will be remove:",recent_locations)

recent_locations.reverse()
print("After reverse:", recent_locations)

recent_locations.sort()
print("After sorting the list", recent_locations)

print("Pizza Count:", fav_food.count("Pizza"))

for foods in fav_food:
    print("my fav are:", foods)

for visit in recent_locations:
    print("I regulaarly visit:", visit)

if "Biriyani" in fav_food:
    print("Yes available")

# list with mixed data types

Order_summary = ["Biriyani", 2, 199.99, True]
print("Total summary:", Order_summary)

# Use enumerate() to get the index value in the list


for index,loaction in enumerate(recent_locations):
    print(f"{index}-->{loaction}")

print("Get top 2 location: ",recent_locations[0:2])

print("last location:", recent_locations[-5])
print("values:", recent_locations[0])