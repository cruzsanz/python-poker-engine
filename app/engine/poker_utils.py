RANKS = "23456789TJQKA"
RANK_ORDER = {
    r: i
    for i, r in enumerate(RANKS)
}

def hand_to_notation(card1, card2):
    r1, s1 = card1[0], card1[1]
    r2, s2 = card2[0], card2[1]


    if RANK_ORDER[r1] < RANK_ORDER[r2]:
        r1, r2 = r2, r1
        s1, s2 = s2, s1

    if r1 == r2:
        return r1 + r2

    suited = "s" if s1 == s2 else "o"

    return r1 + r2 + suited

