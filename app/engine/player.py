class Player:
    def __init__(self, name, stack=100):
        self.name = name
        self.stack = stack

        self.hand = []

        self.position = None

        self.folded = False
        self.all_in = False

        self.current_bet = 0
    def reset_for_hand(self):
        self.hand = []
        self.folded = False
        self.all_in = False

    def __str__(self):
        return self.name
