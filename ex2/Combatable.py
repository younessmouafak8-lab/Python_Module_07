from abc import ABC, abstractmethod
from ex0.Card import Card


class Combatable(ABC):

    def attack(self, target: Card) -> dict:
        ...
    attack = abstractmethod(attack)

    def defend(self, incoming_damage: int) -> dict:
        ...
    defend = abstractmethod(defend)

    def get_combat_stats(self) -> dict:
        ...
    get_combat_stats = abstractmethod(get_combat_stats)
