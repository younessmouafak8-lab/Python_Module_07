from ex1.Deck import Deck
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex0.CreatureCard import CreatureCard


def main() -> None:
    print("\n=== DataDeck Deck Builder ===\n")

    print("Building deck with different card types...")
    deck = Deck()
    cards = [SpellCard("Lightning Bolt", 3, "Legendary",
                       'heal'),
             ArtifactCard("Mana Crystal", 2, "Legendary", 5,
                          'Permanent: +1 mana per turn'),
             CreatureCard("Fire Dragon", 5, 'Legendary', 7, 5, 6)]

    for card in cards:
        deck.add_card(card)

    print(f"{deck.get_deck_stats()}\n")
    print("Drawing and playing cards:\n")
    deck.draw_card()

    print("Polymorphism in action: Same interface, different card behaviors!")


try:
    main()
except Exception as e:
    print(f"{e.__class__.__name__}: {e}")
