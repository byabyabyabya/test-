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
karma_Max = 500
kaaarma = 0  
worlds = ["людей", "дэвов", "асуров", "животных", "голодных духов (претов)", "обитателей ада"]
class Budhist():
    def __init__(self,name,karma=0,day=0, lifeCount = 1):
        self.name = name
        self.__karma = karma
        self.__day = day
        self.lifeCount = lifeCount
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
    player = Budhist(name, 0, 0, 1)
    return player

def one_day(pl):
    p = random.randint(1, 10)
    pP = 0
    global kaaarma
    pl.plusDay()
    kaaarma = pl.get_karma() + kaaarma
    if (p == 1):
        pP = random.randint(1, 5)
        if (pP == 1):
            pl.lifeCount += 1
            raise KillError("Вашего персонажа убили.")
        elif (pP == 2):
            pl.lifeCount += 1
            raise DrunkError("Ваш персонаж спился.")
        elif (pP == 3):
            pl.lifeCount += 1
            raise CarCrashError("Ваш персонаж попал в аварию")
        elif (pP == 4):
            pl.lifeCount += 1
            raise GluttonyError("Ваш персонаж объелся досмерти.")
        elif (pP == 5):
            pl.lifeCount += 1
            raise DepressionError("Ваш персонаж повесился.")
    else:
        pl.plusKarma()
        print("Еще один денёк! Ваша карма: ", kaaarma)
player = GameStart()
budhist_name = player.name
while True:  
    world = random.choice(worlds)
    print(f"\nВы родились в мире {world}.\n")   
    try:
        while True: 
            one_day(player)        
            if (kaaarma >= karma_Max):
                print(player.name, " достиг(ла) просветления за ", player.lifeCount, " попытки.")
                break                    
    except Death as e:
        print(e)
        print(player.name, "прожил(а)", player.get_day(), "дней. Перерождение...")
        continue                         
    break 