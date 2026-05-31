import random


# ─────────────────────────────────────────────────────────────────
# DECK
# ─────────────────────────────────────────────────────────────────

def create_deck():
    suits = ["♥", "♦", "♠", "♣"]
    ranks = [
        ("2", 2), ("3", 3), ("4", 4), ("5", 5), ("6", 6),
        ("7", 7), ("8", 8), ("9", 9), ("10", 10),
        ("J", 10), ("Q", 10), ("K", 10), ("A", 11),
    ]
    deck = []
    for suit in suits:
        for display, value in ranks:
            deck.append({"suit": suit, "value": value, "display": display})
    return deck


def shuffle_deck(deck):
    d = deck[:]
    random.shuffle(d)
    return d


def card_str(card):
    return f"{card['display']}{card['suit']}"


def hand_str(hand):
    return " ".join(card_str(c) for c in hand)


# ─────────────────────────────────────────────────────────────────
# TOTALS
# ─────────────────────────────────────────────────────────────────

def hand_total(hand):
    total = 0
    aces = 0
    for card in hand:
        total += card["value"]
        if card["value"] == 11:
            aces += 1
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


# ─────────────────────────────────────────────────────────────────
# BASIC STRATEGY  (unchanged logic, updated card access)
# ─────────────────────────────────────────────────────────────────

_HARD = {
    5:  {2:'hit',3:'hit',4:'hit',5:'hit',6:'hit',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    6:  {2:'hit',3:'hit',4:'hit',5:'hit',6:'hit',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    7:  {2:'hit',3:'hit',4:'hit',5:'hit',6:'hit',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    8:  {2:'hit',3:'hit',4:'hit',5:'hit',6:'hit',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    9:  {2:'hit',3:'double',4:'double',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    10: {2:'double',3:'double',4:'double',5:'double',6:'double',7:'double',8:'double',9:'double',10:'hit',11:'hit'},
    11: {2:'double',3:'double',4:'double',5:'double',6:'double',7:'double',8:'double',9:'double',10:'double',11:'hit'},
    12: {2:'hit',3:'hit',4:'stand',5:'stand',6:'stand',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    13: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    14: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    15: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    16: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    17: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    18: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    19: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    20: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
}

_SOFT = {
    13: {2:'hit',3:'hit',4:'hit',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    14: {2:'hit',3:'hit',4:'hit',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    15: {2:'hit',3:'hit',4:'double',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    16: {2:'hit',3:'hit',4:'double',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    17: {2:'hit',3:'double',4:'double',5:'double',6:'double',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    18: {2:'stand',3:'double',4:'double',5:'double',6:'double',7:'stand',8:'stand',9:'hit',10:'hit',11:'stand'},
    19: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    20: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    21: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
}

_PAIRS = {
    4:  {2:'hit',3:'hit',4:'hit',5:'split',6:'split',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    6:  {2:'split',3:'split',4:'split',5:'split',6:'split',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    8:  {2:'hit',3:'hit',4:'hit',5:'split',6:'split',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    10: {2:'double',3:'double',4:'double',5:'double',6:'double',7:'double',8:'double',9:'double',10:'hit',11:'hit'},
    12: {2:'split',3:'split',4:'split',5:'split',6:'split',7:'hit',8:'hit',9:'hit',10:'hit',11:'hit'},
    14: {2:'split',3:'split',4:'split',5:'split',6:'split',7:'split',8:'hit',9:'hit',10:'hit',11:'hit'},
    16: {2:'split',3:'split',4:'split',5:'split',6:'split',7:'split',8:'split',9:'split',10:'split',11:'split'},
    18: {2:'split',3:'split',4:'split',5:'split',6:'split',7:'stand',8:'split',9:'split',10:'stand',11:'stand'},
    20: {2:'stand',3:'stand',4:'stand',5:'stand',6:'stand',7:'stand',8:'stand',9:'stand',10:'stand',11:'stand'},
    22: {2:'split',3:'split',4:'split',5:'split',6:'split',7:'split',8:'split',9:'split',10:'split',11:'split'},
}


def get_correct_play(player_hand, dealer_up_card):
    dealer_value = dealer_up_card["value"]
    total = 0
    aces = 0
    is_pair = len(player_hand) == 2 and player_hand[0]["value"] == player_hand[1]["value"]
    pair_value = (player_hand[0]["value"] + player_hand[1]["value"]) if is_pair else 0

    for card in player_hand:
        total += card["value"]
        if card["value"] == 11:
            aces += 1

    has_usable_ace = aces > 0 and total <= 21
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
        has_usable_ace = False

    correct = None
    if is_pair and pair_value in _PAIRS and dealer_value in _PAIRS[pair_value]:
        correct = _PAIRS[pair_value][dealer_value]
    if correct is None:
        if has_usable_ace and len(player_hand) == 2 and total in _SOFT and dealer_value in _SOFT[total]:
            correct = _SOFT[total][dealer_value]
        elif total in _HARD and dealer_value in _HARD[total]:
            correct = _HARD[total][dealer_value]
    return correct or "stand"


def correct_play(player_hand, dealer_up_card, turn):
    correct = get_correct_play(player_hand, dealer_up_card)
    if correct == "double" and turn == "hit":
        return True
    return turn == correct


# ─────────────────────────────────────────────────────────────────
# GAME CLASS  (used by the Flask app)
# ─────────────────────────────────────────────────────────────────

class BlackjackGame:
    def __init__(self):
        deck = shuffle_deck(create_deck())
        self.deck = deck
        self.deck_index = 4
        # deal order: player1, dealer_hole, player2, dealer_up
        self.player_hands = [[deck[0], deck[2]]]
        self.dealer_hand = [deck[1], deck[3]]
        self.active_hand = 0
        self.is_split = False
        self.can_double = [True]
        self.phase = "player"
        self.results = []
        self.stats_recorded = False
        self._check_natural()

    def _draw(self):
        card = self.deck[self.deck_index]
        self.deck_index += 1
        return card

    def _check_natural(self):
        pt = hand_total(self.player_hands[0])
        dt = hand_total(self.dealer_hand)
        if pt == 21 or dt == 21:
            if pt == 21 and dt == 21:
                self.results = ["push"]
            elif pt == 21:
                self.results = ["blackjack"]
            else:
                self.results = ["loss"]
            self.phase = "result"

    def can_split_now(self):
        if self.is_split:
            return False
        h = self.player_hands[0]
        return len(h) == 2 and h[0]["value"] == h[1]["value"]

    def action(self, move):
        if self.phase != "player":
            return {"error": "Not in player phase"}

        hi = self.active_hand
        hand = self.player_hands[hi]
        dealer_up = self.dealer_hand[1]

        is_ok = correct_play(hand, dealer_up, move)
        best = get_correct_play(hand, dealer_up)
        feedback = {"correct": is_ok, "correct_play": best}

        if move == "split":
            self._do_split()
        elif move == "hit":
            hand.append(self._draw())
            self.can_double[hi] = False
            if hand_total(hand) >= 21:
                self._advance_hand()
        elif move == "double":
            hand.append(self._draw())
            self.can_double[hi] = False
            self._advance_hand()
        elif move == "stand":
            self._advance_hand()

        return feedback

    def _do_split(self):
        h = self.player_hands[0]
        self.player_hands = [[h[0], self._draw()], [h[1], self._draw()]]
        self.active_hand = 0
        self.is_split = True
        self.can_double = [True, True]

    def _advance_hand(self):
        if self.is_split and self.active_hand == 0:
            self.active_hand = 1
        else:
            self._dealer_phase()

    def _dealer_phase(self):
        while hand_total(self.dealer_hand) < 17:
            self.dealer_hand.append(self._draw())

        dv = hand_total(self.dealer_hand)
        self.results = []
        for hand in self.player_hands:
            pv = hand_total(hand)
            if pv > 21:
                self.results.append("bust")
            elif dv > 21:
                self.results.append("win")
            elif dv > pv:
                self.results.append("loss")
            elif dv == pv:
                self.results.append("push")
            else:
                self.results.append("win")
        self.phase = "result"

    def to_response(self):
        done = self.phase == "result"
        dealer_out = self.dealer_hand if done else [None, self.dealer_hand[1]]
        return {
            "phase": self.phase,
            "dealer_hand": dealer_out,
            "dealer_total": hand_total(self.dealer_hand) if done else None,
            "player_hands": self.player_hands,
            "player_totals": [hand_total(h) for h in self.player_hands],
            "active_hand": self.active_hand,
            "is_split": self.is_split,
            "can_double": self.can_double,
            "can_split": self.can_split_now(),
            "results": self.results,
        }


# ─────────────────────────────────────────────────────────────────
# CLI  (original loop kept working)
# ─────────────────────────────────────────────────────────────────

def _cli_get_player_hand(shuffled):
    return [shuffled[0], shuffled[2]]


def _cli_get_dealer_hand(shuffled):
    hands = [shuffled[1], shuffled[3]]
    print("dealer showing:", card_str(hands[1]))
    return hands


def _cli_hit_or_stand(shuffled, player_value, player_hand, dealer_hand):
    count = 4

    def is_split(ph):
        return isinstance(ph[0], list)

    if not is_split(player_hand):
        if len(player_hand) == 2 and player_hand[0]["value"] == player_hand[1]["value"]:
            turn = input("hit, stand, double, or split: ").strip().lower()
            print("Correct!" if correct_play(player_hand, dealer_hand[1], turn) else "Incorrect! Check the basic strategy chart.")
            if turn == "split":
                count = _cli_split(shuffled, player_hand, count)

    hands = player_hand if is_split(player_hand) else [player_hand]
    if len(player_value) < len(hands):
        player_value += [0] * (len(hands) - len(player_value))

    for i, hand in enumerate(hands):
        can_double = True
        while True:
            t = hand_total(hand)
            print(f"\nHand {i+1}: {hand_str(hand)} -> total {t}")
            if t >= 21:
                break
            prompt = "hit, stand, or double: " if can_double else "hit or stand: "
            turn = input(prompt).strip().lower()
            print("Correct!" if correct_play(hand, dealer_hand[1], turn) else "Incorrect! Check the basic strategy chart.")
            if turn == "hit":
                hand.append(shuffled[count]); count += 1
                can_double = False
            elif turn == "double" and can_double:
                hand.append(shuffled[count]); count += 1
                break
            elif turn == "stand":
                break
            else:
                print("please enter a valid input")
        player_value[i] = hand_total(hand)

    return player_value, count


def _cli_split(shuffled, player_hand, count):
    if len(player_hand) != 2 or player_hand[0]["value"] != player_hand[1]["value"]:
        print("Cannot split.")
        return count
    first = [player_hand[0]]
    second = [player_hand[1]]
    player_hand[:] = [first, second]
    first.append(shuffled[count]);  count += 1
    second.append(shuffled[count]); count += 1
    print("Hands after split:", [[card_str(c) for c in h] for h in player_hand])
    return count


def _cli_dealer_value(shuffled, dealer_hand, count):
    print("Dealer hand:", hand_str(dealer_hand))
    dv = hand_total(dealer_hand)
    while dv < 17:
        dealer_hand.append(shuffled[count])
        count += 1
        dv = hand_total(dealer_hand)
        print("Dealer draws:", hand_str(dealer_hand))
    return dv


def _cli_win_or_lose(dealer_value, player_value):
    for pv in player_value:
        if pv > 21:
            print("user loss")
        elif dealer_value > 21:
            print("user win")
        elif dealer_value > pv:
            print("user loss")
        elif dealer_value == pv:
            print("push")
        else:
            print("user win")


if __name__ == "__main__":
    while True:
        deck = create_deck()
        shuffled = shuffle_deck(deck)
        player_hand = _cli_get_player_hand(shuffled)
        dealer_hand = _cli_get_dealer_hand(shuffled)
        player_value = [player_hand[0]["value"] + player_hand[1]["value"]]
        print("player hand:", hand_str(player_hand))
        player_value, count = _cli_hit_or_stand(shuffled, player_value, player_hand, dealer_hand)
        dealer_value = _cli_dealer_value(shuffled, dealer_hand, count)
        _cli_win_or_lose(dealer_value, player_value)
