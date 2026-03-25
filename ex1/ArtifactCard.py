from ex0.Card import Card
from enum import Enum
from typing import Dict


class Type(Enum):
    artifact = "Artifact"


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str):
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect
        self.type = Type.artifact.value

    def play(self, game_state: Dict) -> Dict:
        if game_state == {}:
            game_state.update({'card_played': self.name,
                               'mana_used': self.cost,
                               'effect': self.effect})
            return game_state
        return {'card_played': self.name, 'mana_used': self.cost,
                'effect': self.effect}

    def activate_ability(self) -> Dict:
        self.durability -= 1
        return {'activated': self.name}
