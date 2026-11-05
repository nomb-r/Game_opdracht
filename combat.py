from enemies import enemies
from player import get_health, get_damage, take_damage


def combat(enemy_name):

    enemy = enemies[enemy_name]

    enemy_health = enemy["health"]
    enemy_damage = enemy["damage"]

    print(f"A {enemy_name} appears")
    print(f"{enemy_name}'s health: {enemy_health}")
    print(f"{enemy_name}'s damage: {enemy_damage}")

    while enemy_health > 0:

        print("-------------------------------------------")
        print("                 COMBAT")
        print("-------------------------------------------")
        print(f"Your health: {get_health()}")
        print(f"{enemy_name} health: {enemy_health}")
        print("-------------------------------------------")
        print("1. Attack")
        print("2. Run")
        print("-------------------------------------------")

        choice = input("Choose: ")

        if choice == "1":

            enemy_health -= get_damage()

            print(f"\nYou attack the {enemy_name}")

            if enemy_health <= 0:
                print("===========================================")
                print(f"       YOU DEFEATED THE {enemy_name}")
                print("===========================================")
                break

            take_damage(enemy_damage)

            print(f"{enemy_name} is attacking you")

        elif choice == "2":
            print("You cannot escape")
