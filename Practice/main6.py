class LuckyNumberGame:
    def __init__(self, number):
        self.number = number

    def get_next_number(self):
        return self.number + 1

    def display_result(self):
        print(f"You enterred {self.number}. The next number is {self.get_next_number()}.")

    def main():
        user_input = int(input("Enter an integer: "))
        game = LuckyNumberGame(user_input)
        game.display_result()

    if __name__ == "__main__":
        main()
