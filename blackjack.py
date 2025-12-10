import random

def create_deck():
    suits = ["♡", "◆", "♤", "♣"]
    Jack, Queen, King, Ace = 10, 10, 10, 11
    ranks = [2, 3, 4, 5, 6, 7, 8, 9, 10, Jack, Queen, King, Ace]
    deck = []
    for suit in suits:
        for rank in ranks:
            deck.append([suit,rank])
    return deck

def shuffle_deck(deck):
    random.shuffle(deck)
    return deck

def get_player_hand(shuffled):
    hands= [shuffled[0], shuffled[2]]
    return hands

def get_dealer_hand(shuffled):
    hands = [shuffled[1], shuffled[3]]
    print("dealer showing: ", hands[1])
    return hands

def get_player_value(player_hand):
    player_value =  player_hand[0][1] + player_hand[1][1]
    print("player hand: ", player_hand)
    player_value = [player_value]
    return player_value


def hit_or_stand(shuffled, player_value, player_hand, dealer_hand):    
    count = 4  

    def total(hand):
        s = 0
        aces = 0
        for c in hand:
            s += c[1]
            if c[1] == 11:
                aces += 1
        while s > 21 and aces > 0:
            s -= 10
            aces -= 1
        return s

    
    def is_already_split(ph):
        try:
            
            _ = ph[0][0][1] + 0
            return True
        except Exception:
            return False

    
    if not is_already_split(player_hand):
        if len(player_hand) == 2 and player_hand[0][1] == player_hand[1][1]:
            turn = input("hit, stand, double, or split: ").strip().lower()
            is_correct = correct_play(player_hand, dealer_hand[1], turn)
            if not is_correct:
                print("Incorrect play! Check the basic strategy chart.")
            else:
                print("Correct play!")
            if turn == "split":
                count = split(shuffled, player_hand, count)   
            elif turn in ("hit", "double", "stand"):
                pass
            else:
                print("please enter a valid input")

    
    try:
        _ = player_hand[0][0][1] + 0   
        hands = player_hand
    except Exception:
        hands = [player_hand]

    
    if len(player_value) < len(hands):
        player_value += [0] * (len(hands) - len(player_value))

    
    for i in range(len(hands)):
        hand = hands[i]
        can_double = True  
        
        while True:
            t = total(hand)
            print(f"\nHand {i+1}: {hand} -> total {t}")
            if t >= 21:
                break

           
            if can_double:
                prompt = "hit, stand, or double: "
            else:
                prompt = "hit or stand: "
            
            turn = input(prompt).strip().lower()

            is_correct = correct_play(hand, dealer_hand[1], turn)
            if not is_correct:
                print("Incorrect play! Check the basic strategy chart.")
            else:
                print("Correct play!")

            #if turn != right play: xyz

            
            if turn == "hit":
                hand.append(shuffled[count]); count += 1
                can_double = False  # can't double after hitting
            elif turn == "double":
                if can_double:
                    hand.append(shuffled[count]); count += 1
                    break
                else:
                    print("Cannot double after hitting")
            elif turn == "stand":
                break
            else:
                print("please enter a valid input")

        
        player_value[i] = total(hand)

    return player_value, count


def split(shuffled, player_hand, count):
    
    
    if len(player_hand) != 2 or player_hand[0][1] != player_hand[1][1]:
        print("Cannot split — cards must have the same value.")
        return count

    
    first_hand = [player_hand[0]]
    second_hand = [player_hand[1]]

    
    player_hand[:] = [first_hand, second_hand]

    
    first_hand.append(shuffled[count])
    count += 1
    second_hand.append(shuffled[count])
    count += 1

    print("Hands after split:", player_hand)
    return count


def correct_play(player_hand, dealer_up_card, turn):
    """
    Determines if the player made the correct play according to basic strategy.
    Returns True if correct, False if incorrect.
    """
    
    # Hard totals strategy (no usable ace)
    hard_total = {
        5: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'hit', 6: 'hit', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        6: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'hit', 6: 'hit', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        7: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'hit', 6: 'hit', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        8: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'hit', 6: 'hit', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        9: {2: 'hit', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        10: {2: 'double', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'double', 8: 'double', 9: 'double', 10: 'hit', 11: 'hit'},
        11: {2: 'double', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'double', 8: 'double', 9: 'double', 10: 'double', 11: 'hit'},
        12: {2: 'hit', 3: 'hit', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        13: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        14: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        15: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        16: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        17: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        18: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        19: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        20: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
    }
    
    # Soft totals strategy (with usable ace)
    soft_total = {
        13: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        14: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        15: {2: 'hit', 3: 'hit', 4: 'double', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        16: {2: 'hit', 3: 'hit', 4: 'double', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        17: {2: 'hit', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        18: {2: 'stand', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'stand', 8: 'stand', 9: 'hit', 10: 'hit', 11: 'stand'},
        19: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        20: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        21: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
    }
    
    # Pairs strategy
    pairs = {
        4: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'split', 6: 'split', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        6: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        8: {2: 'hit', 3: 'hit', 4: 'hit', 5: 'split', 6: 'split', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        10: {2: 'double', 3: 'double', 4: 'double', 5: 'double', 6: 'double', 7: 'double', 8: 'double', 9: 'double', 10: 'hit', 11: 'hit'},
        12: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'hit', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        14: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'split', 8: 'hit', 9: 'hit', 10: 'hit', 11: 'hit'},
        16: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'split', 8: 'split', 9: 'split', 10: 'split', 11: 'split'},
        18: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'stand', 8: 'split', 9: 'split', 10: 'stand', 11: 'stand'},
        20: {2: 'stand', 3: 'stand', 4: 'stand', 5: 'stand', 6: 'stand', 7: 'stand', 8: 'stand', 9: 'stand', 10: 'stand', 11: 'stand'},
        22: {2: 'split', 3: 'split', 4: 'split', 5: 'split', 6: 'split', 7: 'split', 8: 'split', 9: 'split', 10: 'split', 11: 'split'},
    }
    
    # Calculate player total and check for soft hand or pair
    total = 0
    aces = 0
    is_pair = False
    
    if len(player_hand) == 2 and player_hand[0][1] == player_hand[1][1]:
        is_pair = True
        pair_value = player_hand[0][1] + player_hand[1][1]
    
    for card in player_hand:
        total += card[1]
        if card[1] == 11:
            aces += 1
    
    # Check if we have a usable ace (soft hand)
    has_usable_ace = False
    if aces > 0 and total <= 21:
        has_usable_ace = True
    
    # Adjust for hard total if over 21
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
        has_usable_ace = False
    
    # Determine correct play
    dealer_value = dealer_up_card[1]
    correct_action = None
    
    # Check pairs first (only for initial 2-card hands)
    if is_pair and len(player_hand) == 2:
        if pair_value in pairs and dealer_value in pairs[pair_value]:
            correct_action = pairs[pair_value][dealer_value]
    
    # If not splitting or no pair, check soft/hard totals
    if correct_action is None:
        if has_usable_ace and len(player_hand) == 2:
            if total in soft_total and dealer_value in soft_total[total]:
                correct_action = soft_total[total][dealer_value]
        else:
            if total in hard_total and dealer_value in hard_total[total]:
                correct_action = hard_total[total][dealer_value]
    
    # If we couldn't find a strategy, default to stand
    if correct_action is None:
        correct_action = 'stand'
    
    # Compare with player's action
    if correct_action == 'double' and turn == 'hit':
        return True
    
    return turn == correct_action

def get_dealer_value(shuffled, dealer_hand, player_hand, count):
    print(dealer_hand)
    dealer_value = dealer_hand[0][1] + dealer_hand[1][1]
    while dealer_value < 17:
        dealer_hand.append(shuffled[count])
        print(dealer_hand)
        dealer_value += shuffled[count][1]
        count += 1 

        ace_count = 0
        for card in dealer_hand:
            if card[1] == 11:
                    ace_count += 1

        while dealer_value > 21 and ace_count > 0:
            dealer_value -= 10
            ace_count -= 1
            for i in range(len(dealer_hand)):
                if dealer_hand[i][1] == 11:
                    dealer_hand[i][1] = 1
    return dealer_value




def win_or_lose(dealer_value, player_value):
    for i in range(len(player_value)):
        if player_value[i] > 21:
            print("user loss\n")
        elif dealer_value > 21:
            print("user win\n")
        elif dealer_value > player_value[i]:
            print("user loss\n")
        elif dealer_value == player_value[i]:
            print("push\n")
        else:
            print("user win\n")
            #win += 1

             



while True:
    deck = create_deck()
    shuffled = shuffle_deck(deck)
    player_hand = get_player_hand(shuffled)
    dealer_hand = get_dealer_hand(shuffled)
    player_value = get_player_value(player_hand)
    player_value, count = hit_or_stand(shuffled, player_value, player_hand, dealer_hand)
    dealer_value = get_dealer_value(shuffled, dealer_hand, player_hand, count)
    win_or_lose(dealer_value, player_value)