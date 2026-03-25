from ex0.Card import Card
import random


class Deck:

    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def draw_card(self) -> Card:
        for card in self.cards:
            print(f"Drew: {card.name}")
            print(f"Play result: {card.play({})}\n")
        card = self.cards.pop(0)
        return card

    def get_deck_stats(self) -> dict:
        total_cards = len(self.cards)
        spells = len([card for card in self.cards if card.type == "Spell"])
        artifact = len([card for card in self.cards
                        if card.type == "Artifact"])
        creature = len([card for card in self.cards
                        if card.type == "Creature"])
        costs = sum(card.cost for card in self.cards)
        average = 0 if total_cards == 0 else costs / total_cards
        return {
            'total_cards': total_cards,
            'creatures': creature,
            'spells': spells,
            'artifacts': artifact,
            'avg_cost': float(f"{average:.1f}")
        }
