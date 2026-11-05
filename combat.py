from enemies import enemies
from player import get_health, get_damage, take_damage



def combat(enemy_name):

    enemies = enemies[enemy_name]

    enemy_health = enemy["health"]
    enemy_damage = enemy["damage"]
