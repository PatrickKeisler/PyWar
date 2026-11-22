import random

def create_deck():
    suits = ["Spades", "Hearts", "Diamonds", "Clubs"]

    ranks = {
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "J": 11,
        "Q": 12,
        "K": 13,
        "A": 14
    }

    deck = []

    for suit in suits:
        for rank, value in ranks.items():
            deck.append((f"{rank}-{suit}", value))

    return deck


def shuffle_deck(deck):
    random.shuffle(deck)
    