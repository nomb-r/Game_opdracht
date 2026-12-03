import os


class Act2:

    def __init__(self):
        # CHANGED: these were local variables in act_2(), now they belong to the object
        self.bookshelf_solved = False
        self.has_clock_key = False
        self.has_statue_key = False

    def start(self):  # CHANGED: this was "def act_2():"
        os.system("cls")

        print("===========================================")
        print("             THE FORGOTTEN LIBRARY")
        print("===========================================")
        print("You enter an abandoned library.")
        print("Dust covers the shelves and furniture.")
        print("You see a bookshelf, an old diary,")
        print("a torn note, an ancient manuscript and a door.")
        print("===========================================")

        while True:

            print("1. Check the bookshelf")
            print("2. Read the old diary")
            print("3. Read the torn note")
            print("4. Read the ancient manuscript")
            print("5. Check the door")

            choice = input("Make a choice: ")

            if choice == "1":
                self.check_bookshelf()  # CHANGED

            elif choice == "2":
                self.read_diary()  # CHANGED

            elif choice == "3":
                self.read_clock_note()  # CHANGED

            elif choice == "4":
                self.read_statue_manuscript()  # CHANGED

            elif choice == "5":

                if self.bookshelf_solved == True:  # CHANGED
                    print("You enter the hidden passage.")
                    self.hallway()  # CHANGED: was act_2_hallway(has_clock_key, has_statue_key)
                    return

                else:
                    print("The door is locked.")

            else:
                print("Invalid choice.")

    def check_bookshelf(self):  # CHANGED: no parameter
        os.system("cls")

        if self.bookshelf_solved == True:  # CHANGED
            print("You already solved this puzzle.")
            return  # CHANGED

        books = ["The King", "The Knight", "The Moon", "The Sun"]
        correct_order = ["The Moon", "The Knight", "The King", "The Sun"]
        selected_books = []

        print("===========================================")
        print("                BOOKSHELF")
        print("===========================================")
        print("You find four unusual books.")
        print("They seem to be connected to a mechanism.")
        print("===========================================")

        while True:

            print("Choose a book to move:")

            for i in range(len(books)):
                print(f"{i + 1}. {books[i]}")

            print("5. Leave the bookshelf")

            choice = input("Make a choice: ")

            if choice == "5":
                print("You leave the bookshelf.")
                return  # CHANGED

            elif choice in ["1", "2", "3", "4"]:

                book = books[int(choice) - 1]

                if book in selected_books:
                    print("You already moved this book.")

                else:
                    selected_books.append(book)
                    print(f"You move {book}.")
                    print("Books selected:", selected_books)

                    if len(selected_books) == 4:

                        if selected_books == correct_order:
                            print("You hear a clicking sound.")
                            print("The bookshelf slowly moves aside.")
                            print("A hidden passage is revealed.")
                            self.bookshelf_solved = True  # CHANGED
                            return  # CHANGED

                        else:
                            print("Nothing happens.")
                            print("The books slide back into place.")
                            selected_books = []

            else:
                print("Invalid choice.")

    def read_diary(self):
        os.system("cls")

        print("===========================================")
        print("                 OLD DIARY")
        print("===========================================")
        print("You open an old diary.")
        print("Most of the pages are unreadable.")
        print("One page contains a strange message.")
        print("-------------------------------------------")
        print("When darkness falls, the moon rises.")
        print("The knight protects the king")
        print("until the sun returns.")
        print("===========================================")

    def read_clock_note(self):
        os.system("cls")

        print("===========================================")
        print("                 TORN NOTE")
        print("===========================================")
        print("You find a torn piece of paper.")
        print("It contains a message.")
        print("-------------------------------------------")
        print("The bell rang three times")
        print("before everything fell silent.")
        print("Both hands now point towards")
        print("the same number.")
        print("===========================================")

    def read_statue_manuscript(self):
        os.system("cls")

        print("===========================================")
        print("             ANCIENT MANUSCRIPT")
        print("===========================================")
        print("You examine an ancient manuscript.")
        print("It describes three mysterious figures.")
        print("-------------------------------------------")
        print("The crowned one commands.")
        print("The blade follows.")
        print("The moon watches from behind.")
        print("===========================================")

    def hallway(self):  # CHANGED: was act_2_hallway(has_clock_key, has_statue_key)
        os.system("cls")

        print("===========================================")
        print("              CENTRAL HALLWAY")
        print("===========================================")
        print("You enter a narrow hallway.")
        print("There are three rooms and a sealed gate.")
        print("===========================================")

        while True:

            print("-------------------------------------------")
            print("1. Forgotten Library")
            print("2. Clock Room")
            print("3. Statue Room")
            print("4. Sealed Gate")

            choice = input("Make a choice: ")

            if choice == "1":
                self.library_room()  # CHANGED

            elif choice == "2":
                self.clock_room()  # CHANGED

            elif choice == "3":
                self.statue_room()  # CHANGED

            elif choice == "4":

                if self.has_clock_key == True and self.has_statue_key == True:  # CHANGED
                    print("You insert both keys into the gate.")
                    print("The two locks click open.")
                    print("The sealed gate slowly opens.")
                    print("You enter the next section of the dungeon.")
                    return

                else:
                    print("The gate has two keyholes.")
                    print("You need two keys to open it.")

            else:
                print("Invalid choice.")

    def library_room(self):
        os.system("cls")

        print("===========================================")
        print("             FORGOTTEN LIBRARY")
        print("===========================================")
        print("You return to the library.")
        print("The bookshelf has already moved aside.")
        print("===========================================")

        while True:

            print("1. Read the old diary")
            print("2. Read the torn note")
            print("3. Read the ancient manuscript")
            print("4. Return to the hallway")

            choice = input("Make a choice: ")

            if choice == "1":
                self.read_diary()  # CHANGED

            elif choice == "2":
                self.read_clock_note()  # CHANGED

            elif choice == "3":
                self.read_statue_manuscript()  # CHANGED

            elif choice == "4":
                print("You return to the hallway.")
                return

            else:
                print("Invalid choice.")

    def clock_room(self):  # CHANGED: no parameter
        os.system("cls")

        print("===========================================")
        print("                 CLOCK ROOM")
        print("===========================================")
        print("You enter a room with an old clock.")
        print("The clock has stopped moving.")
        print("===========================================")

        while True:

            if self.has_clock_key == True:  # CHANGED
                print("You already found the key in this room.")
                return  # CHANGED

            print("-------------------------------------------")
            print("1. Inspect the clock")
            print("2. Set the clock")
            print("3. Return to the hallway")

            choice = input("Make a choice: ")

            if choice == "1":
                print("The clock hands can be moved.")
                print("There is a small compartment below it.")

            elif choice == "2":
                time = input("Set the clock (HH:MM): ")

                if time == "03:00":
                    print("You hear a clicking sound.")
                    print("A hidden compartment opens.")
                    print("You find an old key.")
                    print("You take the Clock Key.")
                    self.has_clock_key = True  # CHANGED
                    print("You return to the hallway.")
                    return

                else:
                    print("Nothing happens.")

            elif choice == "3":
                print("You return to the hallway.")
                return  # CHANGED

            else:
                print("Invalid choice.")

    def statue_room(self):  # CHANGED: no parameter
        os.system("cls")

        print("===========================================")
        print("                 STATUE ROOM")
        print("===========================================")
        print("You enter a room with three statues.")
        print("Each statue has a different symbol.")
        print("===========================================")

        while True:

            if self.has_statue_key == True:  # CHANGED
                print("You already found the key in this room.")
                return  # CHANGED

            print("-------------------------------------------")
            print("1. Inspect the statues")
            print("2. Activate the statues")
            print("3. Return to the hallway")

            choice = input("Make a choice: ")

            if choice == "1":
                print("1. Moon")
                print("2. Crown")
                print("3. Sword")
                print("The statues seem to be movable.")

            elif choice == "2":
                print("Choose the order of the statues.")
                print("1. Moon")
                print("2. Crown")
                print("3. Sword")

                order = input("Enter the order of all 3 statues (123): ")

                if order == "231":
                    print("The statues begin to move.")
                    print("A hidden compartment opens.")
                    print("You find an old key.")
                    print("You take the Statue Key.")
                    self.has_statue_key = True  # CHANGED
                    print("You return to the hallway.")
                    return

                else:
                    print("Nothing happens.")
                    print("The statues return to their positions.")

            elif choice == "3":
                print("You return to the hallway.")
                return  # CHANGED

            else:
                print("Invalid choice.")
