from ex4.TournamentCard import TournamentCard
import operator
import random


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards = {}
        self.matches_played = 0

    def register_card(self, card: TournamentCard) -> str:
        self.cards.update({card.id: card})
        return f"(ID: {card.id}):"

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]

        if card1.rating == card2.rating:
            winner, loser = random.choice([(card1, card2), (card2, card1)])
        else:
            winner = card1 if card1.rating > card2.rating else card2
            loser = card2 if winner == card1 else card1
        winner.update_wins(1)
        loser.update_losses(1)
        winner.rating += 16
        loser.rating -= 16
        self.matches_played += 1
        return {
            'winner': winner.id,
            'loser': loser.id,
            'winner_rating': winner.rating,
            'loser_rating': loser.rating
        }

    def get_leaderboard(self) -> list:
        return (sorted(self.cards.values(), key=operator.attrgetter('rating'),
                reverse=True))

    def generate_tournament_report(self) -> dict:
        ratings_sum = sum(card.rating for card in self.cards.values())
        avg_rating = ratings_sum // len(self.cards)
        return {
            'total_cards': len(self.cards),
            'matches_played': self.matches_played,
            'avg_rating': avg_rating,
            'platform_status': 'active'
        }
