from app.engine.player import Player
from app.engine.game import Game

def test_game_starts_with_empty_board():
	game = Game([
		Player("A"),
		Player("B")
	])

	assert game.board == []

def test_deal_flop():
	game = Game([
		Player("A"),
		Player("B")
	])

	assert game.board == []

def test_deal_flop():
	game = Game([
		Player("A"),
		Player("B")
	])

	game.deal_flop()

	assert len(game.board) == 3


def test_deal_turn():
	game = Game([
		Player("A"),
		Player("B")
	])

	game.deal_flop()
	game.deal_turn()

	assert len(game.board) == 4

def test_deal_river():
	game = Game([
		Player("A"),
		Player("B")
	])

	game.deal_flop()
	game.deal_turn()
	game.deal_river()

	assert len(game.board) == 5
