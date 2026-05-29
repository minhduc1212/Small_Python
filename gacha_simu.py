import random

items = ['Black Sword - S Tier', 'Shield - A Tier', 'Bow - B Tier', 'Dagger - C Tier', 'Staff - D Tier']
weights = [0.05, 0.15, 0.30, 0.15, 0.35]
def gacha_pull():
    return random.choices(items, weights)
item = gacha_pull()
print(item)