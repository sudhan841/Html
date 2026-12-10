Pokemon = {'name' : 'Charmander', 'level': 5,  'xp': 34, 'hp': 39, 'attack': 52, 'defense': 43, 'speed': 65, 'type': 'Fire', 'moves': ['Scratch', 'Growl', 'Ember', 'Smokescreen']}

def gain_xp(p, amount):
    p['xp'] += amount
    while p['xp'] >= 100:
        p['xp'] -=100
        p['level'] += 1
    return p

gain_xp(Pokemon, 70)
print(Pokemon)