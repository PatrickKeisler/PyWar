# Import the Deck library
import Deck
import War
#import Player

# Create a variable for the players
player1 = []
player2 = []
player1_score = 0
player2_score = 0
rounds = 0

print("================================================")
print("================== BEGIN GAME ==================")
print("================================================")

# Create the card deck
cards = Deck.create_deck()

# Shuffle the card deck
Deck.shuffle_deck(cards)

# Deal cards to each player
player1,player2 = Deck.deal_cards(cards)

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
print()

while player1 and player2:
    # Break in case we hit 10k rounds
    if rounds == 10001:
        break
    else:    
        rounds += 1
    
    winner = War.play_round(player1,player2)

    if winner == 1:
        player1_score += 1
        print(f"Cards: P1={len(player1)} P2={len(player2)}")
        print(f"Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
    elif winner == 2:
        player2_score += 1
        print(f"Cards: P1={len(player1)} P2={len(player2)}")
        print(f"Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
    else:
        break

print()
if player1 > player2:
    print("================================================")
    print(">>>>>>>>>>>>>>>  Player1 Wins!!  <<<<<<<<<<<<<<<")
    print("================================================")
elif player2 > player1:
    print("================================================")
    print(">>>>>>>>>>>>>>>  Player2 Wins!!  <<<<<<<<<<<<<<<")
    print("================================================")
print()
print(f"Final Cards: P1={len(player1)} P2={len(player2)}")
print(f"Final Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
print(f"Rounds: {rounds}")
