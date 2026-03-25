from ex3.GameStrategy import GameStrategy
from ex3.FantasyCardFactory import FantasyCardFactory
import random


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: list, battlefield: list) -> dict:
        mana_balance = 7
        cards_played = []
        mana_used = 0
        enemies = [FantasyCardFactory().create_artifact,
                   FantasyCardFactory().create_creature,
                   FantasyCardFactory().create_spell]

        for card in hand:
            if mana_used + card.cost <= mana_balance:
                cards_played.append(card.name)
                mana_used += card.cost
        choice = random.choice(enemies)
        Enemy_palyer = choice('Enemy Player')
        targets = self.prioritize_targets([Enemy_palyer.name])

        return {
            'cards_played': cards_played,
            'mana_used': mana_used,
            'targets_attacked': targets,
            'damage_dealt': 8
        }

    def get_strategy_name(self) -> str:
        return self.__class__.__name__

    def prioritize_targets(self, available_targets: list) -> list:
        return available_targets
