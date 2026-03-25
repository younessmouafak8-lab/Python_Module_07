from ex2.EliteCard import EliteCard


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")

    print("EliteCard capabilities:")
    base_classes = EliteCard.__bases__
    for base_class in base_classes:
        methods = [func for func in dir(base_class)
                   if not func.startswith('_')]
        print(f"{base_class.__name__}: {methods}")

    elite_card = EliteCard('Arcane Warrior', 5, "Legend", 5, 5, 8)
    print(f"\nPlaying {elite_card.name} ({elite_card.type}):\n")

    Enemy = EliteCard('Enemy', 5, "Legend", 5, 5, 4)
    print("Combat phase:")
    print(f"Attack result: {elite_card.attack(Enemy)}")
    print(f"Defense result: {elite_card.defend(15)}\n")

    print("Magic phase:")
    Enemies = [EliteCard('Enemy1', 5, "Legend", 5, 5, 4),
               EliteCard('Enemy2', 5, "Legend", 5, 5, 4)]
    print(f"Spell cast: {elite_card.cast_spell('Fireball', Enemies)}")
    print(f"Mana channel: {elite_card.channel_mana(3)}\n")

    print("Multiple interface implementation successful!")


try:
    main()
except Exception as e:
    print(f"{e.__class__.__name__}: {e}")
