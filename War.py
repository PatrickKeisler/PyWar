def play_round(player1, player2):

    p1_card, p1_value = player1.pop()
    p2_card, p2_value = player2.pop()

    print(f"Player 1: {p1_card}")
    print(f"Player 2: {p2_card}")

    if p1_value > p2_value:
        print("Player 1 wins")

    elif p2_value > p1_value:
        print("Player 2 wins")

    else:
        print("WAR!")
    