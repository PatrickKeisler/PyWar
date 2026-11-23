def deal_cards(deck):
    player1 = []
    player2 = []

    while deck:
        player1.append(deck.pop())
        player2.append(deck.pop())

    return player1, player2
