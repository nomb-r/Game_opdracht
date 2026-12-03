class Combat:

    def __init__(self, player, enemy):

        self.player = player
        self.enemy = enemy

    def start(self):

        self.show_intro()

        while self.enemy.health > 0:
            self.show_status()

            choice = input("Choose: ")

            if choice == "1":
                self.attack()

            elif choice == "2":
                print("You cannot escape!")

    def show_intro(self):

        print(f"A {self.enemy.name} appears")
        print(f"{self.enemy.name}'s health: {self.enemy.health}")
        print(f"{self.enemy.name}'s damage: {self.enemy.damage}")

    def show_status(self):

        print("-------------------------------------------")
        print("                 COMBAT")
        print("-------------------------------------------")
        print(f"Your health: {self.player.health}")
        print(f"{self.enemy.name} health: {self.enemy.health}")
        print("-------------------------------------------")
        print("1. Attack")
        print("2. Run")
        print("-------------------------------------------")

    def attack(self):

        # player attacks
        self.enemy.take_damage(self.player.damage)
        print(f"\nYou attack the {self.enemy.name}")

        # Is the enemy dead check
        if self.enemy.health <= 0:
            print("===========================================")
            print(f"       YOU DEFEATED THE {self.enemy.name}")
            print("===========================================")
            return

        # enemy damage
        self.player.take_damage(self.enemy.damage)
        print(f"{self.enemy.name} is attacking you")
