import os
from combat import combat
from enemies import enemies


def act_2():
    os.system("cls")

    bookshelf_solved = False
    has_clock_key = False
    has_statue_key = False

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
            bookshelf_solved = check_bookshelf(bookshelf_solved)

        elif choice == "2":
            read_diary()

        elif choice == "3":
            read_clock_note()

        elif choice == "4":
            read_statue_manuscript()

        elif choice == "5":

            if bookshelf_solved == True:
                print("You enter the hidden passage.")
                act_2_hallway(has_clock_key, has_statue_key)
                return

            else:
                print("The door is locked.")

        else:
            print("Invalid choice.")


def check_bookshelf(bookshelf_solved):
    os.system("cls")

    if bookshelf_solved == True:
        print("You already solved this puzzle.")
        return bookshelf_solved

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
            return bookshelf_solved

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
                        bookshelf_solved = True
                        return bookshelf_solved

                    else:
                        print("Nothing happens.")
                        print("The books slide back into place.")
                        selected_books = []

        else:
            print("Invalid choice.")


def read_diary():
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


def read_clock_note():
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


def read_statue_manuscript():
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


def act_2_hallway(has_clock_key, has_statue_key):
    os.system("cls")

    print("===========================================")
    print("              CENTRAL HALLWAY")
    print("===========================================")
    print("You enter a narrow hallway.")
    print("There are three rooms and a sealed gate.")
    print("===========================================")

    while True:

        print("1. Forgotten Library")
        print("2. Clock Room")
        print("3. Statue Room")
        print("4. Sealed Gate")

        choice = input("Make a choice: ")

        if choice == "1":
            library_room()

        elif choice == "2":
            has_clock_key = clock_room(has_clock_key)

        elif choice == "3":
            has_statue_key = statue_room(has_statue_key)

        elif choice == "4":

            if has_clock_key == True and has_statue_key == True:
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


def library_room():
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
            read_diary()

        elif choice == "2":
            read_clock_note()

        elif choice == "3":
            read_statue_manuscript()

        elif choice == "4":
            print("You return to the hallway.")
            return

        else:
            print("Invalid choice.")


def clock_room(has_clock_key):
    os.system("cls")

    print("===========================================")
    print("                 CLOCK ROOM")
    print("===========================================")
    print("You enter a room with an old clock.")
    print("The clock has stopped moving.")
    print("===========================================")

    while True:

        if has_clock_key == True:
            print("You already found the key in this room.")
            return has_clock_key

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
                has_clock_key = True

            else:
                print("Nothing happens.")

        elif choice == "3":
            print("You return to the hallway.")
            return has_clock_key

        else:
            print("Invalid choice.")


def statue_room(has_statue_key):
    os.system("cls")

    print("===========================================")
    print("                 STATUE ROOM")
    print("===========================================")
    print("You enter a room with three statues.")
    print("Each statue has a different symbol.")
    print("===========================================")

    while True:

        if has_statue_key == True:
            print("You already found the key in this room.")
            return has_statue_key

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

            order = input("Enter the order: ")

            if order == "231":
                print("The statues begin to move.")
                print("A hidden compartment opens.")
                print("You find an old key.")
                print("You take the Statue Key.")
                has_statue_key = True

            else:
                print("Nothing happens.")
                print("The statues return to their positions.")

        elif choice == "3":
            print("You return to the hallway.")
            return has_statue_key

        else:
            print("Invalid choice.")