class CanFly:
    def __init__(self, name):
        self.name = name
        self.height = 0
        self.speed = 0
    def take_off(self):
        pass
    def fly(self):
        pass
    def land(self):
        self.height = 0
        self.speed = 0
    def showInfo(self):
        print(f"{self.name}: высота = {self.height}, скорость = {self.speed}")

class ButterFly(CanFly):
    def take_off(self):
        self.height =435435
    def fly(self):
        self.speed = 0.5
class Rocket(CanFly):
    def take_off(self):
        self.height = 500
        self.speed = 1000
    def land(self):
        self.height = 0
        self.speed = 0
        self.boom()
    def boom(self):
        print("БАБАХ!")
babochka = ButterFly("бабочка")
raketa = Rocket("ядерка")
babochka.fly()
raketa.fly()
babochka.land()
babochka.showInfo()
raketa.showInfo()
raketa.land()