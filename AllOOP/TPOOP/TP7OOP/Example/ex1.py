""" What is Inheritance? """
class Parent:
    def parent_method(self):
        return "Parent method"


class Child(Parent):
    def child_method(self):
        return "Child method"

obj = Child()

print(obj.parent_method())   # Parent method
print(obj.child_method())    # Child method