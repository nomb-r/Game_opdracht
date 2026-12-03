def combat(enemy, player):

    print(f"A {enemy.name} appears")
    print(f"{enemy.name}'s health: {enemy.health}")
    print(f"{enemy.name}'s damage: {enemy.damage}")

    while enemy.health > 0:

        print("-------------------------------------------")
        print("                 COMBAT")
        print("-------------------------------------------")
        print(f"Your health: {player.health}")
        print(f"{enemy.name} health: {enemy.health}")
        print("-------------------------------------------")
        print("1. Attack")
        print("2. Run")
        print("-------------------------------------------")

        choice = input("Choose: ")

        if choice == "1":

            enemy.health -= player.damage

            print(f"\nYou attack the {enemy.name}")

            if enemy.health <= 0:
                print("===========================================")
                print(f"       YOU DEFEATED THE {enemy.name}")
                print("===========================================")
                break

            player.take_damage(enemy.damage)

            print(f"{enemy.name} is attacking you")

        elif choice == "2":
            print("You cannot escape")
