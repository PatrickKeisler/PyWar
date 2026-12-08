# Import the random library
import random

# Function to create a deck of cards
def create_deck():
    # Define the four suits
    suits = ["Spades", "Hearts", "Diamonds", "Clubs"]
    #suits = ["♠", "♥", "♦", "♣"]

    # Define the value of each card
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

    # Loop to build the deck as an array of objects
    for suit in suits:
        for rank, value in ranks.items():
            deck.append((f"{rank}-{suit}", value))

    return deck

# Function to shuffle the cards
def shuffle_deck(deck):
    random.shuffle(deck)

# Function to deal the cards
def deal_cards(deck):
    player1 = []
    player2 = []

    while deck:
        player1.append(deck.pop())
        player2.append(deck.pop())

    return player1, player2
