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

def wait_for_action() -> str:
    """Wait for the player to press Button A or Button B.

    :return: "hit" if Button A is pressed and "stay" if Button B is pressed.
    """
    last_a = cpx.button_a
    last_b = cpx.button_b

    while True:
        current_a = cpx.button_a
        current_b = cpx.button_b

        # A new press of Button A just started.
        if current_a and not last_a:
            # Wait until Button A is released.
            while cpx.button_a:
                time.sleep(0.02)
            return "hit"

        # A new press of Button B just started.
        if current_b and not last_b:
            # Wait until Button B is released.
            while cpx.button_b:
                time.sleep(0.02)
            return "stay"

        # Remember the button states to detect the next new press.
        last_a = current_a
        last_b = current_b
        time.sleep(0.02)


def finish_round(player_total: int, dealer_total: int, score: int) -> int:
    """Determine the round result and update the player's score.

    :param player_total: The player's final total.
    :param dealer_total: The dealer's final total.
    :param score: The player's score before this round.
    :return: The player's score after this round.
    """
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
    player_total = 0
    dealer_total = 0

    print("\n==============================")
    print("New round")
    print("Player score:", score)
    print("Button A = Hit | Button B = Stay")

    while True:
        action = wait_for_action()

        if action == "hit":
            draw = random.randint(1, 10)
            player_total += draw

            print("Player drew:", draw)
            print("Player total:", player_total)

            if player_total == 21:
                print("Player reached exactly 21!")
                print("Player wins.")
                score += 2
                print("Final player total:", player_total)
                print("Final dealer total:", dealer_total, "(dealer did not take a turn)")
                print("Player score:", score)
                time.sleep(5)
                return score

            if player_total > 21:
                print("Player busts.")
                print("Dealer wins.")
                print("Final player total:", player_total)
                print("Final dealer total:", dealer_total, "(dealer did not take a turn)")
                print("Player score:", score)
                time.sleep(5)
                return score
        else:
            break

    print("\nDealer's turn")
    while dealer_total < 17:
        draw = random.randint(1, 10)
        dealer_total += draw
        print("Dealer drew:", draw)
        print("Dealer total:", dealer_total)

    return finish_round(player_total, dealer_total, score)


score = 0

print("Circuit Playground Twenty-One")
print("Press Button A to hit.")
print("Press Button B to stay.")

while True:
    try:
        score = play_round(score)
    except (RuntimeError, ValueError) as error:
        print("A game error occurred:", error)
        print("Resetting the round.")
        time.sleep(2)