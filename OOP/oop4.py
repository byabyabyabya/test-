class Cat:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age
    def set_name(self, name):
        self.__name = name
    def set_age(self, age):
        if (age < 30 and age > 0):
            self.__age = age
        else:
            raise Exception("Недопустимый возрааст")
cat1 = Cat("Musya", 2)
print(cat1.get_name())