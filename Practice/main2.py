class Greeting:
    def __int__(self, name):
        self.name = name

    def say_hello(self):
        print(f"Hello, {self.name}!")

user_name = input("Enter your name: ")
greeting = Greeting(user_name)
greeting.say_hello()