from app.engine.deck import Deck
from app.engine.hand_evaluator import evaluate_hand
from app.engine.constants import POSITION_MAP

class Game:
    def __init__(self, players):
        self.deck = Deck()
        self.players = players
        self.board = []
        self.pot = 0
        self.street = "preflop"
        self.small_blind = 1
        self.big_blind = 2
        self.button = 0

    def reset_hand(self):
        self.deck = Deck()
        self.board = []
        self.pot = 0
        self.street = "preflop"

        for player in self.players:
            player.reset_for_hand()
            player.current_bet = 0
            player.folded = False

    def deal_hole_cards(self):
        for player in self.players:
            player.hand = self.deck.draw_hand()
    
    def deal_flop(self):
        self.board.extend(
            self.deck.draw_cards(3)
        )
    def deal_turn(self):
        self.board.extend(
            self.deck.draw_cards(1)
        )

    def deal_river(self):
        self.board.extend(
            self.deck.draw_cards(1)
        )
    def determine_winner(self):
        scores = {}

        for player in self.players:
            scores[player] = evaluate_hand(
                self.board,
                player.hand
            )
        return min(scores, key=scores.get)
    
    def assign_positions(self):
        positions = POSITION_MAP[len(self.players)]

        for offset, position in enumerate(positions):
            seat = (self.button + offset) % len(self.players)
            self.players[seat].position = position

    def post_blinds(self):
        if len(self.players) == 2:
            sb = self.get_player("BTN")
        else:
            sb = self.get_player("SB")
        bb = self.get_player("BB")

        sb_amount = min(self.small_blind, sb.stack)
        bb_amount = min(self.big_blind, bb.stack)

        sb.stack -= sb_amount
        bb.stack -= bb_amount

        sb.current_bet = sb_amount
        bb.current_bet = bb_amount

        self.pot = sb_amount + bb_amount
    
    def get_player(self, position):

        for player in self.players:
            if player.position == position:
                return player
    
    def move_button(self):
        self.button = (
            self.button + 1
        ) % len(self.players)

    def start_hands(self):
        self.reset_hand()
        self.assign_positions()
        self.post_blinds()
        self.deal_hole_cards()
        