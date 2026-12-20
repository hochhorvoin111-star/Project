""" Method Resolution Order (MRO) """
class A:
    def show(self):
        return "Class A"


class B:
    def show(self):
        return "Class B"


class C(A, B):
    pass


obj = C()

print(obj.show())
print(C.mro())