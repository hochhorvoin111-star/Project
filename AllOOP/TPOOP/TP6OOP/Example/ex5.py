""" The __str__() Method """

class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def __str__(self):
        return (
            f"Name : {self.__name}\n"
            f"Age : {self.__age}"
        )


p = Person("Jerry", 25)

print(p)