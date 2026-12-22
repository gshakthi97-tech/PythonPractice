class student:
    def __init__(self, fname, age):
        self.x=fname
        self.y =age

    def display(self): 
        print(f"Name:{self.x}, Age:{self.y}")


s1=student(fname="Shakthi", age=33)
s1.display()