from Chess import Board
from Chess import ChessPlayer

#allow two engines to play a game of chess against each other and determine the winners
class ChessGame() :

    #returns -1 for a black win, 0 for a draw, 1 for a white win
    def __init__(self, whitePlayer : ChessPlayer.ChessPlayer, blackPlayer : ChessPlayer.ChessPlayer, b = None):
        self.b = b
        if b is None:
            self.b = Board.Board()
            nextBoard = None
        self.whitePlayer = whitePlayer
        self.blackPlayer = blackPlayer

    def run(self) :
        self.moves = 0
        while self.moves<250 : #automatic stalemate if no result after 250 moves
            #if no legal moves, check if it is checkmate or stalemate
            if len(self.b.get_legal_moves()) == 0 :
                if self.b.white_in_check() :
                    return -1
                else :
                    return 0
            # get whites next move
            while True :
                m = self.whitePlayer.next_move(self.b)
                nextBoard = self.b.apply_move(m)
                if m is not None :
                    break
                else :
                    print(f"Invalid move by white: {m}")
            self.b = nextBoard

            # if no legal moves, check if it is checkmate or stalemate
            if len(self.b.get_legal_moves()) == 0:
                if self.b.black_in_check():
                    return 1
                else:
                    return 0
            # get blacks next move
            while True:
                m = self.blackPlayer.next_move(self.b)
                nextBoard = self.b.apply_move(m)
                if m is not None:
                    break
                else:
                    print(f"Invalid move by black: {m}")
            self.b = nextBoard
            self.moves += 1
        return 0

