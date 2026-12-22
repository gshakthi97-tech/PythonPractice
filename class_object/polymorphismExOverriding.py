class student():
    def python(self):
        print("learning python course from scratch")

class student1():
    def java(self):
        print("My java course")

class student2(student1):
    def DE(self):
        print("Finally I'm DE")
    
    def java(self):
        print("For DE Java is course is not required") #overriding the method 


s=student2()
s.DE()
s.java()