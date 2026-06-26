from app.engine.deck import Deck


def test_new_deck_has_52_cards():
    deck = Deck()

    assert len(deck.cards) == 52

def test_draw_removes_card():
    deck = Deck()

    deck.draw()

    assert len(deck.cards) == 51

def test_draw_hand_returns_two_cards():
    deck = Deck()

    hand = deck.draw_hand()

    assert len(hand) == 2

def test_all_cards_are_unique():
    deck = Deck()

    assert len(deck.cards) == len(set(deck.cards))
