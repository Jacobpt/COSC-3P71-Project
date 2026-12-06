import random

from Chess import ChessPlayer
from Chess import Board
#Chess player that makes random moves
class RandomMoveMaker(ChessPlayer.ChessPlayer) :

    def next_move(self, b : Board.Board ):
        legalMoves = b.get_legal_moves()
        return legalMoves[  random.randint(0, len(legalMoves) - 1)]

    def __init__(self, seed = None):
        if not seed is None:
            random.seed(seed)