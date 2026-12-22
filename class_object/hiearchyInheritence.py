class grandfather:
    def car(self):
        print("red car")

class father(grandfather):
    def house(self):
        print("yellow car")

class son(father):
    def factory(self):
        print("black car")

class son1(father):
    def equipment(self):
        print("new car")

s=son1()
s.house()