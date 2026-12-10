# Import the Deck library
import Deck
import War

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
print("***** Player 1 Cards *****")
for name,value in player1:
    print(f"{name}")

# DEBUG
print()
print("***** Player 2 Cards *****")
for name,value in player2:
    print(f"{name}")
print()

while player1 and player2:
    # Break here to avoid an infinite war
    if rounds == 1000:
        print("Time limit reached, so ending the game")
        break
    else:    
        rounds += 1

    print(f"Round Number: {rounds}")

    winner = War.play_round(player1,player2)

    if winner == 1:
        player1_score += 1
        print("Player 1 Wins!!")
        print(f"Cards: P1={len(player1)} P2={len(player2)}")
        print(f"Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
        print()
    elif winner == 2:
        player2_score += 1
        print("Player 2 Wins!!")
        print(f"Cards: P1={len(player1)} P2={len(player2)}")
        print(f"Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
        print()
    else:
        break

if len(player1) > len(player2):
    print("================================================")
    print(">>>>>>>>>>>>>>>  Player1 Wins!!  <<<<<<<<<<<<<<<")
    print("================================================")
elif len(player2) > len(player1):
    print("================================================")
    print(">>>>>>>>>>>>>>>  Player2 Wins!!  <<<<<<<<<<<<<<<")
    print("================================================")
else:
    print("================================================")
    print(">>>>>>>>>>>>>>>>>  Tie Game!!  <<<<<<<<<<<<<<<<<")
    print("================================================")
print()
print(f"Final Cards: P1={len(player1)} P2={len(player2)}")
print(f"Final Score: P1={player1_score} P2={player2_score} Wars={War.war_count}")
print(f"Total Rounds: {rounds}")
