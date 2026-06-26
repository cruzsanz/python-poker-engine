from treys import Card, Evaluator

evaluator = Evaluator()

def evaluate_hand(board_cards, hole_cards):
    board = [Card.new(card) for card in board_cards]
    hand = [Card.new(card) for card in hole_cards]

    return evaluator.evaluate(board, hand)

def get_hand_class(board_cards, hole_cards):
    score = evaluate_hand(board_cards, hole_cards)
    
    rank_class = evaluator.get_rank_class(score)

    return evaluator.class_to_string(rank_class)