import random
class Death(Exception):
    pass
class KillError(Death):
    pass
class DrunkError(Death):
    pass
class CarCrashError(Death):
    pass
class GluttonyError(Death):
    pass
class DepressionError(Death):
    pass
class Budhist():
    def __init__(self,name,karma=0,day=0):
        self.name = name
        self.__karma = karma
        self.__day = day
    def plusKarma(self):
        self.__karma = self.__karma + random.randint(1, 7)
    def get_karma(self):
        return self.__karma
    def plusDay(self):
        self.__day = self.__day + 1
    def get_day(self):
        return self.__day

        
def GameStart():
    name = input("Привет. Добро пожаловать в симулятор жизни. Введите имя вашего буддиста:")
    print("Игра началась...")
    player = Budhist(name, 0, 0)
    return player

def one_day(pl):
    p = random.randint(1, 10)
    pP = 0
    pl.plusDay()
    if (p == 1):
        pP = random.randint(1, 5)
        if (pP == 1):
            raise KillError("Вашего персонажа убили.")
        elif (pP == 2):
            raise DrunkError("Ваш персонаж спился.")
        elif (pP == 3):
            raise CarCrashError("Ваш персонаж попал в аварию")
        elif (pP == 4):
            raise GluttonyError("Ваш персонаж объелся досмерти.")
        elif (pP == 5):
            raise DepressionError("Ваш персонаж повесился.")
    else:
        pl.plusKarma()
        print("Еще один денёк! Ваша карма: ", pl.get_karma())
player = GameStart()
try:
    while player.get_karma() < 500:
        one_day(player)
except Death as e:
    print(e)
    print(player.name," прожил(а) ", player.get_day(), " дней и накопил ", player.get_karma(), " очков кармы.")
else:
    print("Просветление достигнуто!")