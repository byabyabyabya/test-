class Pet:
    count = 0
    legs = 4
    has_tail = True
    def __init__(self, name, age):
        self.__name = ''
        self.__age = 0
        self.set_age(age)
        self.set_name(name)
    def set_age(self, value):
        if isinstance(value, (int, float)) and 0 <= value <= 100:
            self.__age = value
        else:
            raise ValueError("Ошибка в возрасте")
    def set_name(self, value):
        if isinstance(value, str) and value.isalpha():
            self.__name = value
        else:
            raise ValueError("Ошибка в имени")
    def get_age(self):
        return self.__age
    def get_name(self):
        return self.__name
    def __str__(self):
        tail = 'ДА' if self.has_tail else 'НЕТ'
        return f'всего ног: {self.legs} \nХвост присутствует - {tail}'

class Cat(Pet):
    def sound(self):
        print ("Мяу")
class Dog(Pet):
    def sound(self):
        print ("Гав")
class Spider(Pet):
    has_tail = False
    legs = 8
    def sound(self):
        print ("...")
Murzik = Cat("Мурзик", 3)
Bobik = Dog("Бобик", 4)
Petya = Spider("Петенька", 0.1)