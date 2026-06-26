from app.engine.hand_evaluator import get_hand_class

def test_royal_flush():
	board = [
		"Ts",
		"Js",
		"Qs",
		"2d",
		"3h"
	]

	hole = [
		"As",
		"Ks"
	]

	assert get_hand_class(
		board,
		hole
	) == "Royal Flush"
