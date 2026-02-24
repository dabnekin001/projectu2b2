# ============================================
# SECTION 1: What Are Dictionaries?
# ============================================


def run():
    print("=== Section 1: What Are Dictionaries? ===")

    # A dictionary stores data as key-value pairs
    # Syntax: {key: value, key: value, ...}
    player = {
        "name": "Aria",
        "health": 100,
        "attack": 25
    }

    print(player)
    print(f"Player name: {player['name']}")
    print(f"Player health: {player['health']}")

    # You can also create an empty dictionary and add to it
    empty_dict = {}
    print(f"Empty dict: {empty_dict}")

    # Keys must be unique — duplicates overwrite!
    demo = {"a": 1, "b": 2, "a": 99}
    print(f"Duplicate key demo: {demo}")  # "a" is 99, not 1

    # TODO 1: Create a dictionary called "enemy"
    enemy = {
        "name": "Goblin",
        "health": 50,
        "attack": 10,
        "loot": "gold coin"
    }

    print(enemy)

    # TODO 2: Print ONLY the enemy's name using bracket notation
    print(enemy["name"])
    print(enemy["loot"])

    # ============================================
    # SECTION 2: Accessing & Modifying Values
    # ============================================

    def run():
        print("=== Section 2: Accessing & Modifying Values ===")

        player = {"name": "Aria", "health": 100, "attack": 25}

        # ── Bracket Access ──
        print(f"Health: {player['health']}")

        # ⚠️ Accessing a missing key crashes with KeyError!
        # print(player["mana"])  # Uncomment to see the error

        # ── Safe Access with .get() ──
        print(f"Mana (bracket would crash): {player.get('mana')}")  # None
        print(f"Mana (with default): {player.get('mana', 0)}")  # 0
        print(f"Health (with .get): {player.get('health', 0)}")  # 100

        # ── Update an existing value ──
        player["health"] = 80
        print(f"After damage: {player['health']}")  # 80

        # ── Add a brand new key ──
        player["mana"] = 50
        print(f"Added mana: {player}")

        # ── Delete a key ──
        del player["attack"]
        print(f"After removing attack: {player}")

        # TODO 1: Create a dictionary called "weapon"
        weapon = {
            "name": "Iron Sword",
            "damage": 15,
            "durability": 100
        }

        print(f"Weapon damage: {weapon['damage']}")

        # TODO 2: Use .get() to safely print the weapon's "enchantment" key
        print(f"Enchantment: {weapon.get('enchantment', 'None')}")

        # TODO 3: Update the weapon's durability to 85 (it took some hits!)
        weapon["durability"] = 85
        weapon["element"] = "fire"

        print(f"Updated weapon: {weapon}")
        # ============================================
        # SECTION 3: Common Dictionary Methods
        # ============================================

    def run():
        print("=== Section 3: Common Dictionary Methods ===")

        player = {
            "name": "Aria",
            "health": 100,
            "attack": 25,
            "defense": 15
        }

        # ── .keys() — get all keys ──
        print(f"Keys: {list(player.keys())}")

        # ── .values() — get all values ──
        print(f"Values: {list(player.values())}")

        # ── .items() — get all (key, value) pairs ──
        print(f"Items: {list(player.items())}")

        # ── "in" operator — check if KEY exists ──
        print(f"Has 'health'? {'health' in player}")  # True
        print(f"Has 'mana'? {'mana' in player}")  # False

        # ⚠️ "in" checks KEYS, not values!
        print(f"Has 100? {100 in player}")  # False (100 is a value, not a key)
        print(f"Has 100 in values? {100 in player.values()}")  # True

        # ── len() — count pairs ──
        print(f"Number of stats: {len(player)}")

        # ── .pop() — remove and return ──
        removed = player.pop("defense")
        print(f"Removed defense: {removed}")
        print(f"Player now: {player}")

        # TODO 1: Create a dictionary called "shop"
        shop = {
            "health potion": 25,
            "mana potion": 30,
            "antidote": 15,
            "revive crystal": 100
        }

        print(f"Shop items: {list(shop.keys())}")

        # TODO 2: Use the "in" operator to check if "elixir" is in the shop
        print(f"Is 'elixir' available? {'elixir' in shop}")
        print(f"Is 'antidote' available? {'antidote' in shop}")

        # TODO 3: Use .pop() to remove "revive crystal" from the shop
        price = shop.pop("revive crystal")
        print(f"Bought revive crystal for {price} gold!")
        print(f"Remaining shop items: {list(shop.items())}")