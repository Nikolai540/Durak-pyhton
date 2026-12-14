from durak.domain.deck import Deck


def test_only_unique_cards_and_is_empty() -> None:
    deck = Deck(
        seed=42
    )  # seed für tests, shuffled dann immer gleich wenn der seed genutzt wird
    assert deck.remaining_cards() == 36
    assert deck.is_empty() is False


def test_remaining_cards() -> None:
    deck = Deck(seed=42)
    assert deck.remaining_cards() == 36
    [deck.draw() for _ in range(36)]
    assert deck.is_empty() is True
    assert deck.draw() is None


def test_last_card() -> None:
    deck = Deck(seed=42)
    drawn = [deck.draw() for _ in range(36)]

    assert drawn[-1] == deck.trump_card


def test_shuffling_with_seed() -> None:
    deck = Deck(seed=122)
    deck1 = Deck(seed=122)
    deck2 = Deck(seed=333)

    cards = [deck.draw() for _ in range(36)]
    cards1 = [deck1.draw() for _ in range(36)]
    cards2 = [deck2.draw() for _ in range(36)]
    assert cards == cards1
    assert cards != cards2
