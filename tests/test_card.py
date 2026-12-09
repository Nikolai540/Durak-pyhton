from dataclasses import FrozenInstanceError

import pytest

from durak.domain.card import Card, Rank, Suit


def test_card_creation ():
    card = Card(suit=Suit.SPADES, rank = Rank.JACK)
    assert card.suit == Suit.SPADES
    assert card.rank == Rank.JACK
    assert str(card) == "Jack of Spades"


def test_equality ():
    card = Card(suit=Suit.SPADES, rank = Rank.JACK)
    card2 = Card(suit=Suit.SPADES, rank = Rank.JACK)
    card3 = Card(suit=Suit.SPADES, rank = Rank.TEN)
    assert card == card2
    assert card != card3

def test_value() -> None:
    assert Rank.ACE > Rank.KING > Rank.QUEEN > Rank.JACK > Rank.TEN
    assert Rank.SIX < Rank.SEVEN

def test_unchangable() -> None:
    card = Card(suit=Suit.SPADES, rank = Rank.JACK)
    with pytest.raises(FrozenInstanceError):
        card.rank = Rank.SEVEN #type: ignore[misc]