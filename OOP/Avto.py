class Avto:
    def __init__(self, model):
        self.__model = model
    def __str__(self):
        return "\n Модель: {model}".format(model = self.__model)
    def ehat (self):
        print("Автомобиль поехал")

class Gruzovoi(Avto):
    def __init__(self, model):
        super().__init__(model)
        self.bagaznik = 0
    def zagruzit(self):
        print("Загружаем...")
        self.bagaznik += 1
        print("Готово. Текущая загруженность: ", self.bagaznik)  
    def razgruzit(self):
        print("Разгружаем...")
        if self.bagaznik > 0:
            self.bagaznik-=1
        else:
            print("Машина уже разгружена!")
        print("Текущая загруженность:", self.bagaznik)

class Legkovoi(Avto):
    def __init__(self, model, navigator):
        super().__init__(model)
        self.__navigator = navigator
        self.navigator_is_on = False
    def navigator_On(self):
        print("Включаем навигатор...")
        if self.navigator_is_on == False:
            self.navigator_is_on = True
            print("Навигатор включен")
        else:
            print("Ошибка. навигатор уже включен")
    def navigator_Off (self):
        print("Выключаем навигатор...")
        if self.navigator_is_on == True:
            self.navigator_is_on = False
            print("Навигатор выключен")
        else:
            print("Ошибка. навигатор уже выключен")

avto1 = Gruzovoi('Камаз')
avto2 = Legkovoi("Лада", "Яндекс навигатор")

print(avto1)
avto1.zagruzit()
avto1.ehat()
avto1.razgruzit()

print(avto2)
avto2.navigator_On()
avto2.ehat()
avto2.navigator_Off()