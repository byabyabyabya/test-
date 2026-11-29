class Korabli:
    def __init__(self, model):
        self.__model = model
    def __str__(self):
        return "\n Модель: {model}".format(model = self.__model)
    def plavat(self):
        print("\nКорабль поплыл")

class Voeni(Korabli):
    def __init__(self, model, pushka):
        super().__init__(model)
        self.pushka = pushka
    # def __str__(self):
    #     return "\n Модель: {model}, оружие: {pushka}".format(model = self.__model, pushka = self.__pushka)
    def strelyat(self):
        print("\n БАБАХ!!! КОРАБЛЬ АТТАКОВАЛ С ПОМОЩЬЮ:", self.pushka)

class Gruzovoi(Korabli):
    def __init__(self, model):
        super().__init__(model)
        self.load = 0

    def ooo(self):
        print("\n Загружаем корабль...")
        self.load += 1
        print("Текущая загруженность:", self.load)
    def unload(self):
        print("Разгружаем корабль...")
        if self.load > 0:
            self.load -=1
        else:
            print("Корабль уже разгружен!")
        print("Текущая загруженность:", self.load)

warship1 = Voeni("Кораблик Вася", "пушка")
print(warship1)
warship1.plavat()
warship1.strelyat()

print()

cargoship = Gruzovoi("Кораблик Петя")
print(cargoship)
cargoship.plavat()
cargoship.ooo()
cargoship.unload()