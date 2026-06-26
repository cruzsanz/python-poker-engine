from app.trainer import expected_action

def test_aa_button():
	assert expected_action("BTN", "AA") == "Raise"

def test_72o_utg():
	assert expected_action("UTG", "72o") == "Fold"

