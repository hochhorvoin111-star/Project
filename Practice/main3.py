"""class LuckyNumberGame:
    def __init__(self, number):
        self.number = number

    def get_next_number(self):
        return self.number + 1

    def display_result(self):
        print("The next number is:", self.get_next_number())
    

number = int(input("Enter an integer: "))

game = LuckyNumberGame(number)
game.display_result()

"""
import logging

logging.basicConfig(level=logging.DEBUG)

logging.debug("This is a debugging message")
logging.info("The program is running")
logging.warning("Something might be wrong")
logging.error("An error occurred")
logging.critical("A serious error occurred")