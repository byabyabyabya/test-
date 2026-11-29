class Car:
    def __init__(self, color, price, maxspeed, speed):
        self.color = color
        self.price = price
        self.maxspeed = maxspeed
        self.speed = speed
    def printInfo(self):
        print("COLOR: "+ self.color+ " PRICE: " + self.price + " MAX SPEED: " + self.maxspeed + " SPEED NOW: " + self.speed)
    def speednow(self):
        self.speed = input("ВВЕДИТЕ СКОРОСТЬ: ")
toyota = Car("red", "2122321", "200", "0")
toyota.speednow()
toyota.printInfo()