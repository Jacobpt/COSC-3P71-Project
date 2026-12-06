

from Chess import ChessPlayer
from Chess import Board

#play chess with console interface
class UserPlayer(ChessPlayer.ChessPlayer) :

    def next_move(self, b : Board.Board ):
        legalMoves = b.get_legal_moves()
        print(b.printBoard(not b.whiteToMove))
        output = 0
        while True:
            s = input("Enter your next move: ")

            if len(s) == 5:
                promotion = 0
                if s[4].lower() == 'q':
                    promotion = Board.Board.TYPE_QUEEN
                elif s[4].lower() == 'r':
                    promotion = Board.Board.TYPE_ROOK
                elif s[4].lower() == 'b' :
                    promotion = Board.Board.TYPE_BISHOP
                elif s[4].lower() == 'n' :
                    promotion = Board.Board.TYPE_KNIGHT

                output = ((int(s[1]) - 1, (ord(s[0].lower()) - ord('a') )), (int(s[3]) - 1, ord(s[2].lower()) - ord('a')), promotion)
            elif len(s) == 4:
                output = ((int(s[1]) - 1, (ord(s[0].lower()) - ord('a') )), (int(s[3]) - 1, ord(s[2].lower()) - ord('a')))
            if not (output in legalMoves) :
                print("Not a valid moves")
            else :
                break
        return output




    def __init__(self):
        pass