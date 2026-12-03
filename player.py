class Player:

    def __init__(self, health, damage):

        self.health = health
        self.damage = damage

    def take_damage(self, damage):

        self.health -= damage
