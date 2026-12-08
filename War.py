# Import the Deck library
import Deck

cards_pot = []
war_count = 0

def play_round(player1, player2):
    p1_card, p1_value = player1.pop()
    p2_card, p2_value = player2.pop()
    
    print(f"Player 1: {p1_card}")
    print(f"Player 2: {p2_card}")

    if p1_value > p2_value:
        player1.append((p1_card,p1_value))
        player1.append((p2_card,p2_value))
        return 1
    elif p2_value > p1_value:
        player2.append((p1_card,p1_value))
        player2.append((p2_card,p2_value))
        return 2
    else:
        print("============================================")
        print(">>>>>>>>>>>>>>>  IT'S WAR!!  <<<<<<<<<<<<<<<")
        print("============================================")
        cards_pot.append((p1_card, p1_value))
        cards_pot.append((p2_card, p2_value))
        if len(player1) >= 1 and len(player2) >= 1:
            return play_war(player1, player2)
        elif len(player1) == 0:
            print("Player 1 is out of cards")
            while cards_pot:
                player2.append(cards_pot.pop())
        elif len(player2) == 0:
            print("Player 2 is out of cards")
            while cards_pot:
                player1.append(cards_pot.pop())

def play_war(player1, player2):
    global war_count
    war_count += 1
    if len(player1) >= 4:
        p1_w1_card, p1_w1_value = player1.pop()
        p1_w2_card, p1_w2_value = player1.pop()
        p1_w3_card, p1_w3_value = player1.pop()
        p1_w4_card, p1_w4_value = player1.pop()
        cards_pot.append((p1_w1_card, p1_w1_value))
        cards_pot.append((p1_w2_card, p1_w2_value))
        cards_pot.append((p1_w3_card, p1_w3_value))
        cards_pot.append((p1_w4_card, p1_w4_value))
        print(f"Player 1: {p1_w1_card}, {p1_w2_card}, {p1_w3_card}, {p1_w4_card}")
    elif len(player1) >= 3:
        p1_w2_card, p1_w2_value = player1.pop()
        p1_w3_card, p1_w3_value = player1.pop()
        p1_w4_card, p1_w4_value = player1.pop()
        cards_pot.append((p1_w2_card, p1_w2_value))
        cards_pot.append((p1_w3_card, p1_w3_value))
        cards_pot.append((p1_w4_card, p1_w4_value))
        print(f"Player 1: {p1_w2_card}, {p1_w3_card}, {p1_w4_card}")
    elif len(player1) >= 2:
        p1_w3_card, p1_w3_value = player1.pop()
        p1_w4_card, p1_w4_value = player1.pop()
        cards_pot.append((p1_w3_card, p1_w3_value))
        cards_pot.append((p1_w4_card, p1_w4_value))
        print(f"Player 1: {p1_w3_card}, {p1_w4_card}")
    elif len(player1) >= 1:
        p1_w4_card, p1_w4_value = player1.pop()
        cards_pot.append((p1_w4_card, p1_w4_value))
        print(f"Player 1: {p1_w4_card}")
    else:
        print("Player 1 is out of cards")
        while cards_pot:
            player2.append(cards_pot.pop())
        return -1
    
    if len(player2) >= 4:
        p2_w1_card, p2_w1_value = player2.pop()
        p2_w2_card, p2_w2_value = player2.pop()
        p2_w3_card, p2_w3_value = player2.pop()
        p2_w4_card, p2_w4_value = player2.pop()
        cards_pot.append((p2_w1_card, p2_w1_value))
        cards_pot.append((p2_w2_card, p2_w2_value))
        cards_pot.append((p2_w3_card, p2_w3_value))
        cards_pot.append((p2_w4_card, p2_w4_value))
        print(f"Player 2: {p2_w1_card}, {p2_w2_card}, {p2_w3_card}, {p2_w4_card}")
    elif len(player2) >= 3:
        p2_w2_card, p2_w2_value = player2.pop()
        p2_w3_card, p2_w3_value = player2.pop()
        p2_w4_card, p2_w4_value = player2.pop()
        cards_pot.append((p2_w2_card, p2_w2_value))
        cards_pot.append((p2_w3_card, p2_w3_value))
        cards_pot.append((p2_w4_card, p2_w4_value))
        print(f"Player 2: {p2_w2_card}, {p2_w3_card}, {p2_w4_card}")
    elif len(player2) >= 2:
        p2_w3_card, p2_w3_value = player2.pop()
        p2_w4_card, p2_w4_value = player2.pop()
        cards_pot.append((p2_w3_card, p2_w3_value))
        cards_pot.append((p2_w4_card, p2_w4_value))
        print(f"Player 2: {p2_w3_card}, {p2_w4_card}")
    elif len(player2) >= 1:
        p2_w4_card, p2_w4_value = player2.pop()
        cards_pot.append((p2_w4_card, p2_w4_value))
        print(f"Player 2: {p2_w4_card}")
    else:
        print("Player 2 is out of cards")
        while cards_pot:
            player1.append(cards_pot.pop())
        return -1

    if p1_w4_value > p2_w4_value:
        while cards_pot:
            player1.append(cards_pot.pop())
        return 1
    elif p2_w4_value > p1_w4_value:
        while cards_pot:
            player2.append(cards_pot.pop())
        return 2
    else:
        print("============================================")
        print(">>>>>>>>>>>>  IT'S WAR AGAIN!!  <<<<<<<<<<<<")
        print("============================================")
        return play_war(player1, player2)
