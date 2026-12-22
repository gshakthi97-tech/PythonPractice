class dad():
    def house(self):
        print("I owe the house")

class mom():
    def gold(self):
        print("savings from money")

class son(dad, mom):
    def car(self):
        print("parents gift for birthday")

s=son()
s.car()
s.gold()