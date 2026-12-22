trip ={
    "trip_id":"UB123445",
    "pickup": "BTM",
    "drop":"institute",
    "driver":"Shakthi",
    "status":"completed"
}

# # to access dict values  ---

# print(trip["driver"])  
# print(trip["status"])

# #Method 1.get()
# # 2. keys 3. values

# print(trip.get("driver"))
# print(trip.get("noting"))

# print(trip.keys())

# print(trip.values())

# for key, value in trip.items():
#     print(key,":",value)

trip.update({"car-model":"kwid"})
print(trip)

print(trip.pop("car-model"))

print(trip)

# using tuple will create new dictionary

tripp = {
    "trip_id":"0980",
    "pick-up":"bangalore",
    "drop": ["HSR","BTM", "KAS","IAS colony"],
    "status":"completed"
}

for locations in tripp["drop"]:
    print("Dropping points in bangalore are:", locations)

# List will have multiple dictionary -- also, multiple dictionay