from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy
from typing import Dict


class GameEngine:

    def __init__(self) -> None:
        self.cards = []
        self.cards_info = None
        self.factory = None
        self.strategy = None
        self.total_turns = 0
        self.total_cards = 0
        self.damage = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy
        print(f"Factory: {factory.__class__.__name__}")
        print(f"Strategy: {strategy.__class__.__name__}")
        print(f"Available types: {factory.get_supported_types()}\n")

    def simulate_turn(self) -> Dict:
        self.total_turns += 1
        self.total_cards += 3
        self.damage += 8
        self.cards = [
            self.factory.create_creature("Fire Dragon"),
            self.factory.create_creature("Goblin Warrior"),
            self.factory.create_spell(" Lightning Bol")
        ]
        result = self.strategy.execute_turn(self.cards, battlefield=[])
        self.cards_info = [f"{card.name} ({card.cost})" for card in self.cards]
        return result

    def get_engine_status(self) -> Dict:
        return {
            'turns_simulated': self.total_turns,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.damage,
            'cards_created': self.total_cards
        }
