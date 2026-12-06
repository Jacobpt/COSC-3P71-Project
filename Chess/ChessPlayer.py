from abc import ABC, abstractmethod
from Chess import Board
#Abstract class for any chess player/engine

class ChessPlayer(ABC) :

    @abstractmethod
    def next_move(self, b : Board.Board):
        #return a move from board b
        pass