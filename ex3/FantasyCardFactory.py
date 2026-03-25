from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex3.CardFactory import CardFactory
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
import random
from enum import Enum
from typing import Dict


class Rarity(Enum):
    COMMON = 'Common'
    RARE = 'Rare'
    EPIC = 'Epic'
    LEGENDARY = 'Legendary'


class FantasyCardFactory(CardFactory):

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        cost = 5
        if name_or_power == "Goblin Warrior":
            cost = 2
        return CreatureCard(name_or_power, cost, Rarity.LEGENDARY.value,
                            4, 6, 6)

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        return SpellCard(name_or_power, 3, Rarity.RARE.value, 'damage')

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        return ArtifactCard(name_or_power, 5, Rarity.EPIC.value, 5,
                            "+1 mana / turn")

    def create_themed_deck(self, size: int) -> Dict:
        cards = []
        creators = [
            self.create_creature('dragon'),
            self.create_creature('goblin'),
            self.create_spell('fireball'),
            self.create_artifact('mana_ring')
        ]
        for i in range(size):
            cards.append(random.choice(creators))
        return {'deck': cards, 'size': size}

    def get_supported_types(self) -> Dict:
        return {"creatures": ['dragon', 'goblin'], "spells": ['fireball'],
                'artifact': ['mana_ring']}
