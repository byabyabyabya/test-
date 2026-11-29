class Pet:
    count = 0
    legs = 4
    has_tail = True
    def __init__(self, name, age):
        self.name = ''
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
            self.name = value
        else:
            raise ValueError("Ошибка в имени")
    def get_age(self):
        return self.__age
    def get_name(self):
        return self.name
    def __str__(self):
        tail = 'ДА' if self.has_tail else 'НЕТ'
        return f'всего ног: {self.legs} \nХвост присутствует - {tail}'

    def walk(self):
        print(f'\n{self.name}: просто гуляет')

class Cat(Pet):
    def sound(self):
        print ("Мяу")
    def walk(self):
        super().walk()
        print(f'\n{self.name}: мягко крадется по крыше')

class Dog(Pet):
    def sound(self):
        print ("Гав")
    def walk(self):
        print(f'\n{self.name}: бежит рядом на поводке')

class Spider(Pet):

    has_tail = False
    legs = 8
    def sound(self):
        print ("...")
Murzik = Cat("Мурзик", 3)
Murzik.walk()
Bobik = Dog("Бобик", 4)
Bobik.walk()
Petya = Spider("Петенька", 0.1)
Petya.walk()