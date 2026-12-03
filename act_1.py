import os
from combat import Combat
from enemies import GhostKnight, MiniBoss


class Act1:

    def __init__(self, player, game_timer):

        # Act 1 remembers the player and the timer
        self.player = player
        self.game_timer = game_timer

        self.has_key = False
        self.mini_boss_defeated = False

    def start(self):
        # Play the whole act from start to finish
        self.start_room()
        self.hallway()

    def start_room(self):
        os.system("cls")

        print("===========================================")
        print("               THE DARK ROOM")
        print("===========================================")
        print("You wake up in a dark room.")
        print("You see a desk, a small box and a door.")
        print("===========================================\n")

        while True:

            choices = ["Check the desk",
                       "Check the box", "Open the door", "Exit"]

            choices_number = 0

            for item in choices:
                choices_number += 1
                print(f"{choices_number}. {item}")

            print("-------------------------------------------")

            choice = int(input("Make a choice: "))

            if choice == 1:
                self.check_desk()

            elif choice == 2:
                self.check_box()

            elif choice == 3:
                door_opened = self.open_door()

                if door_opened == True:
                    return

            elif choice == 4:
                return

    def check_desk(self):
        os.system("cls")

        print("===========================================")
        print("                 THE DESK")
        print("===========================================")
        print("You walk over to the desk.")
        print("There is a letter for you on the desk.")
        print("===========================================")

        choice = input("Do you want to read the letter? (yes/no): ")

        if choice == "yes":
            print("Dit is een demo")
        else:
            print("You leave the letter alone.")

    def check_box(self):
        os.system("cls")

        print("===========================================")
        print("                  THE BOX")
        print("===========================================")
        print("You walk over to the box.")

        if self.has_key == True:
            print("The box is empty. You already took the key.")
            print("===========================================")
            return

        print("You see a key in the box.")

        choice = input("Do you want to take the key? (yes/no): ")

        if choice == "yes":
            self.has_key = True
            print("You take the key.")

        else:
            print("You leave the key in the box.")

        print("===========================================")

    def open_door(self):
        os.system("cls")

        print("===========================================")
        print("                 THE DOOR")
        print("===========================================")
        print("You walk to the door.")

        choice = input("Do you want to open the door? (yes/no): ")

        if choice == "yes" and self.has_key == True:
            print("You open the door and enter the hallway.")
            print("===========================================")
            return True

        elif choice == "yes":
            print("You dont have the key, go find it.")
            print("===========================================")
            return False

        else:
            print("You leave the door alone.")
            print("===========================================")
            return False

    def hallway(self):
        os.system("cls")

        print("===========================================")
        print("                  HALLWAY")
        print("===========================================")
        print("You enter the hallway.")
        print("There are 3 different doors that you can choose from.")
        print("===========================================\n")

        while True:

            choices = ["First door", "Second door", "Third door", "Exit"]

            choices_number = 0

            for item in choices:
                choices_number += 1
                print(f"{choices_number}. {item}")

            print("-------------------------------------------")

            choice = int(input("Choose a door: "))

            if choice == 1:
                self.first_door()

            elif choice == 2:
                self.second_door()

            elif choice == 3:
                self.third_door()

                # NEW: after the mini boss, Act 1 is finished
                if self.mini_boss_defeated == True:
                    return

            elif choice == 4:
                self.game_timer.show_time()
                exit()

    def first_door(self):
        os.system("cls")

        print("===========================================")
        print("              THE FIRST DOOR")
        print("===========================================")
        print("You open the first door.")
        print("Its a dark room that is faintly lit by candles.")
        print("You walk into the room.")
        print("The door behind you suddenly locks.")
        print("At the end of the room you see a corpse.")
        print("The corpse suddenly comes to life!")
        print("===========================================")

        fight = Combat(self.player, GhostKnight())
        fight.start()

    def second_door(self):
        os.system("cls")

        print("===========================================")
        print("              THE SECOND DOOR")
        print("===========================================")
        print("You open the second door.")
        print("You walk into the room.")
        print("There is writing on the wall.")
        print("===========================================")

        choice = input("Do you want to read the writing? (yes/no): ")

        if choice == "yes":
            print("-------------------------------------------")
            print("Sometimes the way forward is backwards.")
            print()
            print("                    476")
            print("-------------------------------------------")

        else:
            print("You ignore the writing.")

    def third_door(self):
        os.system("cls")

        print("===========================================")
        print("               THE THIRD DOOR")
        print("===========================================")
        print("You open the third door.")
        print("You walk into the room.")
        print("At the end of the room is a big door with some sort of lock.")
        print("===========================================")

        choice = input("Do you want to inspect the lock? (yes/no): ")

        if choice == "yes":
            print("-------------------------------------------")
            print("The lock needs a 3 digit code.")
            print("-------------------------------------------")

            code = input("Enter the code: ")

            if code == "674":
                print("You hear a click.")
                print("The lock opens.")

                self.mini_boss()

            else:
                print("The code is incorrect.")

        else:
            print("You leave the lock alone.")

    def mini_boss(self):
        os.system("cls")

        print("===========================================")
        print("                 MINI BOSS")
        print("===========================================")
        print("You enter a large room.")
        print("The door slams shut behind you.")
        print("Something is waiting for you...")
        print("===========================================")

        fight = Combat(self.player, MiniBoss())
        fight.start()

        # NEW: remember that the mini boss is beaten
        self.mini_boss_defeated = True
