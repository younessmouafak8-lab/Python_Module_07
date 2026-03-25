from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical
import random
from typing import Dict


class EliteCard(Card, Combatable, Magical):

    def __init__(self, name: str, cost: int, rarity: str, damage: int,
                 defense: int, mana: int) -> None:
        super().__init__(name, cost, rarity)
        self.type = "Elite Card"
        self.damage = damage
        self.defense = defense
        self.mana = mana

    def play(self, game_state: dict) -> Dict:
        if game_state == {}:
            game_state.update({'card_played': self.name,
                               'mana_used': self.cost,
                               'effect': 'Creature summoned to battlefield'})
            return game_state
        return {'card_played': self.name, 'mana_used': self.cost,
                'effect': 'Creature summoned to battlefield'}

    def attack(self, target: Card) -> dict:
        return {'attacker': self.name, 'target': target.name,
                'damage': self.damage, 'combat_type': 'melee'}

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        random.shuffle(targets)
        self.mana -= 4
        targets = [target.name for target in targets]
        return {'caster': self.name, 'spell': spell_name,
                'targets': targets, 'mana_used': 4}

    def defend(self, incoming_damage: int) -> dict:
        damage_taken = incoming_damage - self.defense
        if damage_taken < 0:
            damage_taken = None
        if damage_taken > 10:
            alive = False
        else:
            alive = True
        return {'defender': self.name, 'damage_taken': damage_taken,
                'damage_blocked': self.defense, 'still_alive': alive}

    def get_combat_stats(self) -> dict:
        return {
            'name': self.name,
            'damage': self.damage,
            'defense': self.defense
        }

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {
            'channeled': amount,
            'total_mana': self.mana
        }

    def get_magic_stats(self) -> dict:
        return {
            'caster': self.name,
            'current_mana': self.mana
        }
