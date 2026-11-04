enemies = {
    "Ghost Knight": {
        "health": 20,
        "damage": 5
    },
    "Mini Boss": {
        "health": 50,
        "damage": 10
    },
    "Skeleton": {
        "health": 15,
        "damage": 3
    }
}


def show_enemy(enemy_name):

    enemy = enemies[enemy_name]

    print(f"A {enemy_name} appears!")
    print(f"{enemy_name}'s health: {enemy['health']}")
    print(f"{enemy_name}'s damage: {enemy['damage']}")

    return enemy['health'], enemy['damage']
