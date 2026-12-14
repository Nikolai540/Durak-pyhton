from durak.domain.card import Card, Rank, Suit
from durak.domain.rules import Rules


def test_same_suit_higher_rank() -> None:

    attack = Card(Suit.HEARTS, Rank.JACK)
    defense = Card(Suit.HEARTS, Rank.ACE)
    assert Rules.can_beat(attack, defense, Suit.CLUBS) is True


def test_same_suit_lower_rank() -> None:
    attack = Card(Suit.HEARTS, Rank.JACK)
    defense = Card(Suit.HEARTS, Rank.EIGHT)
    assert Rules.can_beat(attack, defense, Suit.CLUBS) is False


def test_same_card() -> None:

    attack = Card(Suit.HEARTS, Rank.JACK)
    defense = Card(Suit.HEARTS, Rank.JACK)
    assert Rules.can_beat(attack, defense, Suit.CLUBS) is False


def test_trump_vs_no_trump() -> None:

    attack = Card(Suit.CLUBS, Rank.JACK)
    defense = Card(Suit.HEARTS, Rank.JACK)
    assert Rules.can_beat(attack, defense, Suit.CLUBS) is False


def test_no_trump_vs_trump() -> None:

    attack = Card(Suit.CLUBS, Rank.JACK)
    defense = Card(Suit.HEARTS, Rank.JACK)
    assert Rules.can_beat(attack, defense, Suit.HEARTS) is True


def test_trump_vs_trump() -> None:

    attack = Card(Suit.HEARTS, Rank.EIGHT)
    defense = Card(Suit.HEARTS, Rank.ACE)
    assert Rules.can_beat(attack, defense, Suit.HEARTS) is True


def test_trump_vs_lower_trump() -> None:

    attack = Card(Suit.HEARTS, Rank.ACE)
    defense = Card(Suit.HEARTS, Rank.JACK)
    assert Rules.can_beat(attack, defense, Suit.HEARTS) is False


def test_different_suit_no_trump() -> None:

    attack = Card(Suit.SPADES, Rank.NINE)
    defense = Card(Suit.DIAMONDS, Rank.ACE)
    assert Rules.can_beat(attack, defense, Suit.HEARTS) is False
