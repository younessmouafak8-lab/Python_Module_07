from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform
from enum import Enum


class Rarity(Enum):
    COMMON = 'Common'
    RARE = 'Rare'
    EPIC = 'Epic'
    LEGENDARY = 'Legendary'


def main() -> None:
    print("\n=== DataDeck Tournament Platform ===\n")

    print("\nRegistering Tournament Cards...\n")
    cards = [TournamentCard("Fire Dragon", 5, Rarity.LEGENDARY.value,
                            "dragon_001", 1200),
             TournamentCard("Ice Wizard", 5, Rarity.RARE.value,
                            "wizard_001", 1150)]
    tourney_platform = TournamentPlatform()

    for card in cards:
        print(f"{card.name} {tourney_platform.register_card(card)}")
        parents = card.__class__.__bases__
        print(f"- Interfaces: {[parent.__name__ for parent in parents]}")
        print(f"- Rating: {card.rating}")
        print(f"- Record: {card.wins}-{card.losses}\n")

    print("Creating tournament match...")
    result = tourney_platform.create_match("dragon_001", "wizard_001")
    print(f"Match result: {result}\n")

    print("Tournament Leaderboard:")
    leader_board = tourney_platform.get_leaderboard()
    for i, card in enumerate(leader_board, 1):
        print(f"{i}. {card.name} - Rating: {card.rating} "
              f"({card.wins}-{card.losses})")

    print("\nPlatform Report: ")
    print(tourney_platform.generate_tournament_report())

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


try:
    main()
except Exception as e:
    print(f"{e.__class__.__name__}: {e}")
