from Chess import AlphaBetaEngine
from Chess import RandomMoveMaker
from Chess import ChessGame

wins = 0
losses = 0
draws = 0

for i in range(3):
    ai = AlphaBetaEngine.AlphaBetaEngine()
    random_player = RandomMoveMaker.RandomMoveMaker(i)

    game = ChessGame.ChessGame(random_player, ai)
    result = game.run()

    if result == -1:
        wins += 1
    elif result == 1:
        losses += 1
    else:
        draws += 1

    print("Game", i + 1, "Result:", result, "Moves:", game.moves)

print("Wins:", wins)
print("Losses:", losses)
print("Draws:", draws)
print("Win rate:", wins / 3 * 100, "%")