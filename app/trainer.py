from app.ranges import RANGES

POSITIONS = list(RANGES.keys())

def expected_action(position, hand):
    """
    Returns:
        'Raise' or 'Fold'
    """

    if hand in RANGES[position]:
        return "Raise"

    return "Fold"


def evaluate_decision(position, hand, action):
    """
    action should be 'Raise' or 'Fold'
    """

    expected = expected_action(position, hand)

    return {
        "correct": action == expected,
        "expected_action": expected
    }


def get_range_context(hand, position):
    allowed_positions = [
        pos for pos in RANGES.keys()
        if hand in RANGES[pos]
    ]

    if not allowed_positions:
        return (
            f"{hand} is not opened from any position "
            f"in this range set."
        )

    position_order = list(RANGES.keys())

    best_position = max(
        allowed_positions,
        key=lambda p: position_order.index(p)
    )

    if position in allowed_positions:
        return (
            f"{hand} is opened from: "
            f"{', '.join(allowed_positions)} "
            f"(includes {position})"
        )

    return (
        f"{hand} is NOT opened from {position}. "
        f"It is opened from: "
        f"{', '.join(allowed_positions)}.\n"
        f"Best opening position: {best_position}"
    )