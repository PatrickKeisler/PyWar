# Import the random library
import random

# Create the card deck as an list of tuples (array of objects)
cards = [
    ("2-Spades", 2),
    ("3-Spades", 3),
    ("4-Spades", 4),
    ("5-Spades", 5),
    ("6-Spades", 6),
    ("7-Spades", 7),
    ("8-Spades", 8),
    ("9-Spades", 9),
    ("10-Spades", 10),
    ("J-Spades", 11),
    ("Q-Spades", 12),
    ("K-Spades", 13),
    ("A-Spades", 14),
    ("2-Hearts", 2),
    ("3-Hearts", 3),
    ("4-Hearts", 4),
    ("5-Hearts", 5),
    ("6-Hearts", 6),
    ("7-Hearts", 7),
    ("8-Hearts", 8),
    ("9-Hearts", 9),
    ("10-Hearts", 10),
    ("J-Hearts", 11),
    ("Q-Hearts", 12),
    ("K-Hearts", 13),
    ("A-Hearts", 14),
    ("2-Diamonds", 2),
    ("3-Diamonds", 3),
    ("4-Diamonds", 4),
    ("5-Diamonds", 5),
    ("6-Diamonds", 6),
    ("7-Diamonds", 7),
    ("8-Diamonds", 8),
    ("9-Diamonds", 9),
    ("10-Diamonds", 10),
    ("J-Diamonds", 11),
    ("Q-Diamonds", 12),
    ("K-Diamonds", 13),
    ("A-Diamonds", 14),
    ("2-Clubs", 2),
    ("3-Clubs", 3),
    ("4-Clubs", 4),
    ("5-Clubs", 5),
    ("6-Clubs", 6),
    ("7-Clubs", 7),
    ("8-Clubs", 8),
    ("9-Clubs", 9),
    ("10-Clubs", 10),
    ("J-Clubs", 11),
    ("Q-Clubs", 12),
    ("K-Clubs", 13),
    ("A-Clubs", 14)
]

# Shuffle the cards
random.shuffle(cards)

# Create a variable for the players
player1 = []
player2 = []
player1_score = 0
player2_score = 0

# Deal the cards
while cards:
    player1.append(cards.pop())
    player2.append(cards.pop())

# DEBUG
print("***** Player1 *****")
for name,value in player1:
    print(f"{name}")

print(len(player1))
    
print()
print("***** Player2 *****")
for name,value in player2:
    print(f"{name}")

# Play the game
print()
print("*****GAME TIME*****")

while 1 == 1:
    player1_card,player1_card_value = player1.pop()
    player2_card,player2_card_value = player2.pop()
    print("Player 1:", player1_card)
    print("Player 2:", player2_card)

    if player1_card_value > player2_card_value:
        print("WINNER: Player 1\n")
        player1_score += 1
    elif player1_card_value < player2_card_value:
        print("WINNER: Player 2\n")
        player2_score += 1
    else:
        print("WAR!!!\n")
        
        # Player 1 war cards
        if len(player1) > 0:
            player1_war1_card,player1_war1_card_value = player1.pop()
            print("Player 1 card 1:", player1_war1_card)
        else:
            print("Player 1 is out of cards")
            player1_war4_card_value = 0
        if len(player1) > 0:
            player1_war2_card,player1_war2_card_value = player1.pop()
            print("Player 1 card 2:", player1_war2_card)
        else:
            player1_war4_card_value = player1_war1_card_value
            print("Player 1 is out of cards")
        if len(player1) > 0:
            player1_war3_card,player1_war3_card_value = player1.pop()
            print("Player 1 card 3:", player1_war3_card)
        else:
            print("Player 1 is out of cards")
            player1_war4_card_value = player1_war2_card_value
        if len(player1) > 0:
            player1_war4_card,player1_war4_card_value = player1.pop()
            print("Player 1 WAR:", player1_war4_card)
        else:
            print("Player 1 is out of cards")
            player1_war4_card_value = player1_war3_card_value

        # Player 2 war cards
        if len(player2) > 0:
            player2_war1_card,player2_war1_card_value = player2.pop()
            print("Player 2 card 1:", player2_war1_card)
        else:
            print("Player 2 is out of cards")
            player2_war4_card_value = 0
        if len(player2) > 0:
            player2_war2_card,player2_war2_card_value = player2.pop()
            print("Player 2 card 2:", player2_war2_card)
        else:
            print("Player 2 is out of cards")
            player2_war4_card_value = player1_war1_card_value
        if len(player2) > 0:
            player2_war3_card,player2_war3_card_value = player2.pop()
            print("Player 2 card 3:", player2_war3_card)
        else:
            print("Player 2 is out of cards")
            player2_war4_card_value = player1_war2_card_value
        if len(player2) > 0:
            player2_war4_card,player2_war4_card_value = player2.pop()
            print("Player 2 WAR:", player2_war4_card)
        else:
            print("Player 2 is out of cards")
            player2_war4_card_value = player1_war3_card_value

        if player1_war4_card_value > player2_war4_card_value:
            print("WINNER: Player 1\n")
            player1_score += 1
        elif player1_war4_card_value < player2_war4_card_value:
            print("WINNER: Player 2\n")
            player2_score += 1
        else:
            print("2nd WAR!!!\n")

    if len(player1) == 0:
        print("Player 1 is out of cards")
        break
    if len(player2) == 0:
        print("Player 2 is out of cards")
        break

print()
print("*****FINAL SCORE*****")
print("Player 1:",player1_score)
print("Player 2:",player2_score)

