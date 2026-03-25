from ex0.CreatureCard import CreatureCard


def main() -> None:
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")
    card = CreatureCard("Fire Dragon", 5, 'Legendary', 7, 5, 6)
    print("CreatureCard Info:\n", card.get_card_info())

    print(f"\nPlaying Fire Dragon with {card.mana} mana available:")
    print("Playable:", card.is_playable(card.mana))
    print(f"Play result: {card.play(game_state={})}\n")

    card2 = CreatureCard("Goblin Warrior", 4, 'Legendary', 6, 7, 6)
    print(f"{card.name} attacks {card2.name}:")
    print(f"Attack result: {card.attack_target(card2)}\n")

    print(f"Testing insufficient mana ({card.mana} available):")
    print(f"Playable: {card.is_playable(card.mana)}\n")

    print("Abstract pattern successfully demonstrated!")


try:
    main()
except Exception as e:
    print(f"{e.__class__.__name__}: {e}")
