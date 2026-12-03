import random


class Enemy:

    def __init__(self, name, min_health, max_health, min_damage, max_damage):

        self.name = name

        self.health = random.randint(min_health, max_health)
        self.damage = random.randint(min_damage, max_damage)

    def take_damage(self, damage):

        self.health -= damage

 # Name, min health, max health, min damage, max damage        # Name, min health, max health, min damage, max damage

    # fight = Combat(player, ##############())
    # fight.start()           ^enemy name^


class GhostKnight(Enemy):

    def __init__(self):
        super().__init__("Ghost Knight", 15, 25, 3, 7)


class MiniBoss(Enemy):

    def __init__(self):
        super().__init__("Mini Boss", 40, 60, 8, 12)


class Skeleton(Enemy):

    def __init__(self):
        super().__init__("Skeleton", 10, 20, 2, 4)
