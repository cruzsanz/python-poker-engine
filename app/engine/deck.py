import random

RANKS = "23456789TJQKA"
SUITS = "shdc"


class Deck:
    def __init__(self):
        self.cards = [r + s for r in RANKS for s in SUITS]
        random.shuffle(self.cards)

    def draw(self):
        return self.cards.pop()
    
    def draw_cards(self, n):
        return [self.draw() for _ in range(n)]

    def draw_hand(self, n=2):
        return self.draw_cards(n)
