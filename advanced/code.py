from adafruit_circuitplayground.express import cpx

# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    pass

import random
import time

from adafruit_circuitplayground.express import cpx

def create_deck() -> list:
    """Create a standard 52-card deck.

    :return: A list containing 52 cards.
    """
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    deck = []

    for suit in suits:
        for rank in ranks:
            deck.append(rank + " of " + suit)

    return deck


def card_rank(card: str) -> str:
    """Return the rank from a full card name.

    :param card: A card in the form "Rank of Suit".
    :return: The card rank.
    """
    # For example, "10 of Hearts" becomes "10".
    return card.split(" ")[0]


def calculate_hand(cards: list) -> int:
    """Calculate the highest valid hand total.

    Aces begin with a value of 11 and change to 1 when needed to avoid a bust.

    :param cards: The cards in the hand.
    :return: The best valid hand total.
    """
    total = 0
    ace_count = 0

    for card in cards:
        rank = card_rank(card)
        if rank == "A":
            total += 11
            ace_count += 1
        elif rank in ["J", "Q", "K"]:
            total += 10
        else:
            try:
                card_value = int(rank)
            except ValueError:
                raise ValueError("Unexpected card rank: " + rank)

            if card_value < 2 or card_value > 10:
                raise ValueError("Unexpected card rank: " + rank)

            total += card_value

    # Change Aces from 11 to 1 until the hand is no longer over 21.
    while total > 21 and ace_count > 0:
        total -= 10
        ace_count -= 1

    return total


def draw_card(deck: list) -> str:
    """Draw a random card and remove it from the deck.

    :param deck: The cards that remain in the deck.
    :return: The card that was drawn.
    """
    if len(deck) == 0:
        raise ValueError("The deck is empty.")

    # Choose a valid index for a card still in the deck.
    position = random.randrange(len(deck))
    card = deck[position]
    deck.pop(position)
    return card


def wait_for_action() -> str:
    """Wait for the player to press Button A or Button B.

    :return: "hit" if Button A is pressed and "stay" if Button B is pressed.
    """
    last_a = cpx.button_a
    last_b = cpx.button_b

    while True:
        current_a = cpx.button_a
        current_b = cpx.button_b

        if current_a and not last_a:
            while cpx.button_a:
                time.sleep(0.02)
            return "hit"

        if current_b and not last_b:
            while cpx.button_b:
                time.sleep(0.02)
            return "stay"

        last_a = current_a
        last_b = current_b
        time.sleep(0.02)


def finish_round(player_cards: list, dealer_cards: list, score: int) -> int:
    """Compare the hands and update the player's score.

    :param player_cards: The cards in the player's hand.
    :param dealer_cards: The cards in the dealer's hand.
    :param score: The player's score before this round.
    :return: The player's score after this round.
    """
    player_total = calculate_hand(player_cards)
    dealer_total = calculate_hand(dealer_cards)

    print("\nFinal player total:", player_total)
    print("Final dealer total:", dealer_total)

    if player_total > 21:
        print("Player busts. Dealer wins.")
    elif dealer_total > 21:
        print("Dealer busts. Player wins.")
        score += 1
    elif player_total > dealer_total:
        print("Player wins.")
        score += 1
    elif dealer_total > player_total:
        print("Dealer wins.")
    else:
        print("The round is a tie.")

    print("Player score:", score)
    time.sleep(5)
    return score


def play_round(score: int) -> int:
    """Play one round and update the player's score.

    :param score: The player's score before this round.
    :return: The player's score after this round.
    """
    deck = create_deck()
    player_cards = []
    dealer_cards = []

    print("\n==============================")
    print("New round")
    print("Player score:", score)
    print("Button A = Hit | Button B = Stay")

    while True:
        action = wait_for_action()

        if action == "hit":
            card = draw_card(deck)
            player_cards.append(card)
            player_total = calculate_hand(player_cards)

            print("Player drew:", card)
            print("Player total:", player_total)

            if player_total == 21:
                print("Player reached exactly 21!")
                print("Player wins.")
                score += 2
                print("Final player total:", player_total)
                print("Final dealer total:", calculate_hand(dealer_cards), "(dealer did not take a turn)")
                print("Player score:", score)
                time.sleep(5)
                return score

            if player_total > 21:
                print("Player busts.")
                print("Dealer wins.")
                print("Final player total:", player_total)
                print("Final dealer total:", calculate_hand(dealer_cards), "(dealer did not take a turn)")
                print("Player score:", score)
                time.sleep(5)
                return score
        else:
            break

    print("\nDealer's turn")
    while calculate_hand(dealer_cards) < 17:
        card = draw_card(deck)
        dealer_cards.append(card)
        print("Dealer drew:", card)
        print("Dealer total:", calculate_hand(dealer_cards))

    return finish_round(player_cards, dealer_cards, score)


score = 0

print("Circuit Playground Twenty-One")
print("Press Button A to hit.")
print("Press Button B to stay.")

while True:
    try:
        score = play_round(score)
    except (IndexError, RuntimeError, ValueError) as error:
        print("A game error occurred:", error)
        print("Resetting the round.")
        time.sleep(2)