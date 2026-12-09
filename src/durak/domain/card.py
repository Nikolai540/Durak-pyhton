from dataclasses import dataclass
from enum import Enum, IntEnum


class Suit(str, Enum):
    HEARTS = "hearts"
    DIAMONDS = "diamonds"
    SPADES = "spades"
    CLUBS = "clubs"

class Rank(IntEnum):

    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13
    ACE = 14

class Card:
    suit: Suit
    rank: Rank

    @dataclass(frozen=True)
    def __str__(self) -> str:
        return f"{self.rank.name.title()} of {self.suit.value.title()}"
