class grandfather:
    def car(self):
        print("red car")

class father(grandfather):
    def house(self):
        print("yellow car")

class son(father):
    def factory(self):
        print("black car")

s=son()
s.car()
s.house()
s.factory()