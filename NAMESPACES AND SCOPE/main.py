""" DAY 12
NAMESPACES AND SCOPE!""" 

enemies = 1 

# local scope

def increase_enemies():
    return enemies + 1
    enemies = 2  #under the function means = local scope.
    print(f"enemies inside function: {enemies}")

increase_enemies()
print(f"enimes outside functon: {enemies}")

#Global scope

player_health = 10

def drink_potion():
    potion_strength = 2 
    print(player_health)

drink_potion()
print(player_health)

game_level = 10
eneimes = ["skeleton", "Zombie", "Alien"]

def create_enemy():
    new_enemy = ""
    if game_level < 5:
        new_enemy = eneimes[0]

    print(new_enemy)


# Modifying Global scope.

enemies = 1 

def increase_enemies(enemy):
    print(f"enemies inside function: {enemies}")
    return enemy +1

enemies = increase_enemies(enemies)
print(f"enimes outside functon: {enemies}")