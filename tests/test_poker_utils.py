from app.engine.poker_utils import hand_to_notation

def test_pair():
	assert hand_to_notation("As", "Ah") == "AA"

def test_suited():
	assert hand_to_notation("As", "Ks") == "AKs"

def test_offsuit():
	assert hand_to_notation("Ad", "Kh") == "AKo"

def test_rank_order():
	assert hand_to_notation("2s", "As") == "A2s"


