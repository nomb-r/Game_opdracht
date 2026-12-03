import os
import time

# This empty command turns on colors in the Windows terminal
os.system("")


class Color:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    PURPLE = "\033[95m"
    CYAN = "\033[96m"
    GRAY = "\033[90m"
    RESET = "\033[0m"


def type_text(text, color=Color.RESET, speed=0.03):
    # Switch to the chosen color
    print(color, end="")

    # Print the text one letter at a time
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(speed)

    # Switch back to the normal color and go to the next line
    print(Color.RESET)
