import random

from durak.domain.card import Card, Rank, Suit


class Deck:
    def __init__(self, seed: int | None = None) -> None:
        self._cards: list[Card] = [
            Card(suit=suit, rank=rank) for suit in Suit for rank in Rank
        ]
        rng = random.Random(seed)
        rng.shuffle(self._cards)
        self.trump_card: Card = self._cards[0]
        self.trump_suit: Suit = self.trump_card.suit

    def is_empty(self) -> bool:
        return len(self._cards) == 0

    def remaining_cards(self) -> int:
        return len(self._cards)

    def draw(self) -> Card | None:
        if self.is_empty():
            return None
        return self._cards.pop()
