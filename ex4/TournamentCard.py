from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str, card_id: str,
                 rating: int):
        super().__init__(name, cost, rarity)
        self.id = card_id
        self.wins = 0
        self.losses = 0
        self.rating = rating
        self.defense = 5
        self.damage = 8

    def play(self, game_state: dict) -> dict:
        if game_state == {}:
            game_state.update({'card_played': self.name,
                               'mana_used': self.cost,
                               'effect': 'Creature summoned to battlefield'})
            return game_state
        return {'card_played': self.name, 'mana_used': self.cost,
                'effect': 'Creature summoned to battlefield'}

    def attack(self, target) -> dict:
        return {'attacker': self.name, 'target': target.name,
                'damage': self.damage, 'combat_type': 'melee'}

    def calculate_rating(self) -> int:
        return self.rating

    def get_tournament_stats(self) -> dict:
        return {
            'name': self.name,
            'id': self.id,
            'rating': self.rating,
            'wins': self.wins,
            'losses': self.losses
        }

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

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses

    def get_rank_info(self) -> dict:
        return {
            'rating': self.rating,
            'wins': self.wins,
            'losses': self.losses
        }
