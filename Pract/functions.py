def welcome():
    print("Hi everybody, how are you")

welcome()

def greet(name):
    print(f"Hello {name}, how are you ")

greet("Shakthi")

def greet1(name):
    print(f"Hi {name}") 

greet1("Rishav")

def add(a,b):
    return a+b
result = add(5,3)

print("Sum:", result)

# Args ---> Accept multiple positional arguments, it allows you to pass any number of values into a function
# Args --> Args tuple
# **Args --> Accept multiple keyword arguments (like key = value pairs)
# Internally kwargs

def add_all(*args):
    total = 0
    for i in args:
        total += i

    return total 

print(add_all(1,2,3,4))

def print_info(**kwargs):   
    for key,value in kwargs.items():
        print(f"{key}:{value}")
print_info(name="Rishav", age=3)


def create_profile(**kwargs):
    print("User details")
    for key,value in kwargs.items():
        print(f"{key}:{value}")
create_profile(name="Shakthi", age=31, city="Bangalore")


# def calculate_bill(*items):
#     for key,val in items.items():
#         print(f"{key}:{val}")

