import os
from act_1 import Act1
from act_2 import Act2
# from act_3 import Act3
from game_timer import GameTimer
from player import Player

game_timer = GameTimer()
player = Player(100, 10)


def main_menu():
    os.system("cls")
    choices = ["Start Game", "Credits", "Exit"]

    choices_number = 0
    print("===========================================")
    print("▓█████▄  █    ██  ███▄    █   ▄████ ▓█████  ▒█████   ███▄    █ \n▒██▀ ██▌ ██  ▓██▒ ██ ▀█   █  ██▒ ▀█▒▓█   ▀ ▒██▒  ██▒ ██ ▀█   █ \n░██   █▌▓██  ▒██░▓██  ▀█ ██▒▒██░▄▄▄░▒███   ▒██░  ██▒▓██  ▀█ ██▒\n░▓█▄   ▌▓▓█  ░██░▓██▒  ▐▌██▒░▓█  ██▓▒▓█  ▄ ▒██   ██░▓██▒  ▐▌██▒\n░▒████▓ ▒▒█████▓ ▒██░   ▓██░░▒▓███▀▒░▒████▒░ ████▓▒░▒██░   ▓██░\n ▒▒▓  ▒ ░▒▓▒ ▒ ▒ ░ ▒░   ▒ ▒  ░▒   ▒ ░░ ▒░ ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ \n ░ ▒  ▒ ░░▒░ ░ ░ ░ ░░   ░ ▒░  ░   ░  ░ ░  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░\n ░ ░  ░  ░░░ ░ ░    ░   ░ ░ ░ ░   ░    ░   ░ ░ ░ ▒     ░   ░ ░ \n   ░       ░              ░       ░    ░  ░    ░ ░           ░ \n ░")
    print("===========================================")
    print("Choose one of the following options.")
    print("===========================================\n")

    for item in choices:
        choices_number += 1
        print(f"{choices_number}. {item}")

    print("===========================================")

    choice = int(input("\nMake a choice: "))

    if choice == 1:
        start_game()

    elif choice == 2:
        credits()

    elif choice == 3:
        exit()


def start_game():
    os.system("cls")
    game_timer.start()

    # Act 1
    act_1 = Act1(player, game_timer)
    act_1.start()

    # Act 2
    act_2 = Act2()
    act_2.start()

    # show how long it took
    game_timer.show_time()


def credits():
    os.system("cls")

    print("===========================================")
    print("                  CREDITS")
    print("===========================================")
    print()
    print("                Made by:")
    print("             Mohamed Ali")
    print("          Thomas van Lingen")
    print()
    print("===========================================")


if __name__ == "__main__":
    main_menu()
