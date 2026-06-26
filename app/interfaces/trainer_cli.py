import random

from app.engine.deck import Deck
from app.database import (
    init_db, log_decision, get_high_score, save_high_score)
from app.ranges import RANGES
from app.trainer import POSITIONS
from app.trainer import (
    evaluate_decision,
    get_range_context
)
from app.engine.poker_utils import hand_to_notation
ACTION_NAMES = {
    "1": "Fold",
    "2": "Raise"
}


def get_action_prompt(): 
    print("\nAction options:") 
    print("f = Fold") 
    print("r = Raise") 
    while True: 
        prompt = "Your action (f/r" 
        prompt += "): " 
        action = input(prompt).strip().lower() 
        if action == "f": 
            return "1" 
        if action == "r": 
            return "2" 
        print("Invalid input. use 'f' or 'r'.")

def main(): 
    init_db() 
    current_streak = 0 
    high_score = get_high_score() 
    while True: 
        deck = Deck()
        position = random.choice(POSITIONS) 
        card1, card2 = deck.draw_hand() 
        hand = hand_to_notation(card1, card2) 
        print(f"\nPosition: {position}") 
        print(f"Hand: {card1} {card2} ({hand})") 
        action = get_action_prompt()
        action_name = ACTION_NAMES[action] 
        result = evaluate_decision( position, hand, action_name)
        if result["correct"]: 
            current_streak+=1 
            if current_streak > high_score: 
                high_score = current_streak 
                save_high_score(high_score)
                print("New High Score") 
            print(f"Correct Streak: {current_streak}") 
        else: 
            print("\nIncorrect") 
            print(f"Position: {position}") 
            print(f"Hand: {hand}") 
            print(f"Expected Action: {result['expected_action']}") 
            print("\nRange Context:") 
            print(get_range_context(hand, position)) 
            print(f"\nYour streak ended at: {current_streak}") 
            print(f"High Score: {high_score}") 
            current_streak = 0 
            play_again = input( "\nTry again? (y/n): " ).strip().lower() 
            if play_again != "y": 
                break 
        log_decision(position, hand, action_name, result["expected_action"], result["correct"])

if __name__ == "__main__":
    main()
