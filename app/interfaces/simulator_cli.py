from app.engine.player import Player
from app.engine.game import Game
from app.engine.hand_evaluator import get_hand_class

def main():
    hero = Player("Hero")
    villain = Player("Villain")

    game = Game([hero, villain])

    game.deal_hole_cards()

    game.deal_flop()
    game.deal_turn()
    game.deal_river()

    winner = game.determine_winner()

    print(f"Board: {' '.join(game.board)}")

    print("\nHands:")

    for player in game.players:
        hand_class = get_hand_class(
            game.board,
            player.hand
        )

        print(
            f"{player.name}: "
            f"{' '.join(player.hand)} "
            f"({hand_class})"
        )
    print(f"Winner: {winner}")
if __name__ == "__main__":
    main()

