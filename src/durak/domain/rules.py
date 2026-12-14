from durak.domain.card import Card, Suit


class Rules:
    @staticmethod
    def can_beat(attack: Card, defense: Card, trump: Suit) -> bool:
        if defense.suit == attack.suit:  # Fall wenn gleiches zeichen
            return defense.rank > attack.rank
        elif (
            defense.suit == trump and attack.suit != trump
        ):  # Fall wenn Verteidiger mit Trumpf schlagen will
            return True
        return False
