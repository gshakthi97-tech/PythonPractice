a = 10
print(a)

list = ["Shakthi","Rishav","Maya","Deepa"]

for list in list:
    print(list)

fruits = ["Mango","Apple","Banana","DragonFruit"]

for fruits in fruits:
    print(fruits)

a=20.0
print(a, type(a))

marks = 35
if marks >= 35:
    print("Pass")
elif marks > 40:
    print("Pass")
else:
    print("fail")

username = input("Enter Username: ")
password = input("Enter the password: ")

if username == "admin" and password == "12345":
    print("login successful")
else:
    print("Invalid credentials")

saved_username = input("Enter the username: ")
saved_password = input("Enter the password: ")

if username == saved_username and password == saved_password:
    print("login successful")
else:
    print("Invalid")