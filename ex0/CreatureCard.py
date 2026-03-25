from ex0.Card import Card
from enum import Enum


class Type(Enum):
    creature = "Creature"


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 health: int, mana: int) -> None:
        super().__init__(name, cost, rarity)
        if attack > 0:
            self.attack = attack
        else:
            raise ValueError("attack must be a positive integer")
        if health > 0:
            self.health = health
        else:
            raise ValueError("health must be a positive integer")
        self.type = Type.creature.value
        self.mana = mana

    def play(self, game_state: dict) -> dict:
        self.mana -= self.cost
        if game_state == {}:
            game_state.update({'card_played': self.name,
                               'mana_used': self.cost,
                               'effect': 'Creature summoned to battlefield'})
            return game_state
        return {'card_played': self.name, 'mana_used': self.cost,
                'effect': 'Creature summoned to battlefield'}

    def attack_target(self, target: Card) -> dict:
        return {"attacker": self.name, "target": target.name,
                "damage_dealt": self.attack, 'combat_resolved': True}

    def get_card_info(self) -> None:
        dic = super().get_card_info()
        dic.update({"attack": self.attack, "health": self.health,
                    "type": self.type})
        return dic
