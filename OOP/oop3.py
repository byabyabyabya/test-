# class Person:
#     __count = 0
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age
#         Person.__count += 1
#     def __str__(self):
#         return "Name {}, age: {}".format(self.__name, self.__age)
#     def get_count(self):
#         return self.__count
#     def get_name(self):
#         return self.name
#     def get_age(self, name):
#             return self.age
#     def set_name(self):
#          self.__name = name
# vasya = Person("vasyatka", 15)
# print(vasya)
# print(vasya.get_count())
# vasya.set_name("vasily petrovich")