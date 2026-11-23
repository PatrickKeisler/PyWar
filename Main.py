# Import the Deck library
import Deck
import Player
import War

# Create a variable for the players
player1 = []
player2 = []
player1_score = 0
player2_score = 0

# Create the card deck
deck = Deck.create_deck()

# Shuffle the card deck
Deck.shuffle_deck(deck)

# Deal cards to each player
player1,player2 = Player.deal_cards(deck)

# DEBUG
print()
print("***** Player1 *****")
for name,value in player1:
    print(f"{name}")

# DEBUG
print()
print("***** Player2 *****")
for name,value in player2:
    print(f"{name}")

War.play_round(player1,player2)
