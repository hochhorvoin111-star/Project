""" Public and Private Attributes """

class Person:
    def __init__(self, name, age):
        self.name = name        # public
        self._city = "Phnom Penh"   # protected (by convention)
        self.__age = age        # private (name-mangled)

p = Person("Jerry", 25)

print(p.name)        # Jerry       (public: normal access)
print(p._city)       # Phnom Penh  (works, but signals "internal use")
# print(p.__age)     # AttributeError

# Name mangling in action
print(p._Person__age)   # 25  (still reachable via the mangled name)
print(p.__dict__)