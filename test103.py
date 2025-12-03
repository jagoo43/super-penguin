class bird:
    def __init__(self):
        self.type="bird"
    def fly(self):
        print("bird can fly")
    def eat(self):
        print("bird can eat")
class parrot(bird):
    def __init__(self):
        super().__init__()
        self.type="parrot"
    def size(self):
        print("parrot is small")
    def speed(self):
        print("parrot is slow")
b1=parrot()
b1.fly()
b1.eat()
b1.speed()
b1.size()

    
    