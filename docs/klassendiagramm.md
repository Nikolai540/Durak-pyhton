```mermaid
classDiagram
    direction TB

    class Suit {
        <<enumeration>>
        HEARTS = "hearts"
        DIAMONDS = "diamonds"
        CLUBS = "clubs"
        SPADES = "spades"
    }

    class Rank {
        <<enumeration>>
        SIX = 6
        SEVEN = 7
        EIGHT = 8
        NINE = 9
        TEN = 10
        JACK = 11
        QUEEN = 12
        KING = 13
        ACE = 14
    }

    class Card {
        <<frozen dataclass>>
        +Suit suit
        +Rank rank
        +__str__() str
    }

    class Deck {
        -list~Card~ _cards
        +Suit trump_suit
        +Card trump_card
        +__init__(seed: int | None)
        +draw() Card | None
        +remaining() int
        +is_empty() bool
    }

    class TablePair {
        +Card attack_card
        +Card | None defense_card
        +is_beaten() bool
    }

    class Table {
        +list~TablePair~ pairs
        +add_attack(card: Card) None
        +defend_pair(index: int, card: Card) None
        +all_ranks() set~Rank~
        +unbeaten_count() int
        +clear() list~Card~
    }

    class Rules {
        <<stateless / service>>
        +can_beat(attack: Card, defense: Card, trump: Suit) bool
        +can_attack(card: Card, table: Table, defender_hand_size: int) bool
    }

    class Player {
        +str id
        +str name
        +bool is_bot
        +list~Card~ hand
        +draw_until_six(deck: Deck) None
        +remove_card(card: Card) None
    }

    class BotStrategy {
        +choose_attack(hand: list~Card~, table: Table, trump: Suit) Card | None
        +choose_defense(hand: list~Card~, attack: Card, trump: Suit) Card | None
    }

    class GamePhase {
        <<enumeration>>
        ATTACKING
        DEFENDING
        ROUND_END
        GAME_OVER
    }

    class GameState {
        +Deck deck
        +Table table
        +list~Player~ players
        +int attacker_idx
        +int defender_idx
        +GamePhase phase
        +list~Card~ discard_pile
        +Player | None winner
        +play_attack(player_id: str, card: Card) None
        +play_defense(player_id: str, pair_idx: int, card: Card) None
        +take_cards(player_id: str) None
        +pass_turn(player_id: str) None
    }

    Card --> Suit : uses
    Card --> Rank : uses
    Deck *-- "0..36" Card : contains
    TablePair *-- "1..2" Card : holds
    Table *-- "0..6" TablePair : manages
    Player o-- "0..36" Card : hand
    GameState *-- "1" Deck : owns
    GameState *-- "1" Table : owns
    GameState *-- "2" Player : players
    GameState --> GamePhase : current phase
    GameState ..> Rules : validates moves
    GameState ..> BotStrategy : triggers bot
```