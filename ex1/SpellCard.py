from ex0.Card import Card
from enum import Enum
from typing import Dict


class Type(Enum):
    spell = "Spell"


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 effect_type: str) -> None:
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.type = Type.spell.value

    def play(self, game_state: Dict) -> Dict:
        if game_state == {}:
            game_state.update({'card_played': self.name,
                               'mana_used': self.cost,
                               'effect': 'Deal 3 damage to target'})
            return game_state
        return {'card_played': self.name, 'mana_used': self.cost,
                'effect': 'Deal 3 damage to target'}

    def resolve_effect(self, targets: list) -> Dict:
        return {
            'effect_type': self.effect_type,
            'targets': targets,
            'resolved': True
        }
