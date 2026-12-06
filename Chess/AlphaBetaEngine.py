
from Chess import ChessPlayer
from Chess import Board

class AlphaBetaEngine(ChessPlayer) :

#What the Board class comes with, which should be enough to program Alpha Beta with minimal chess knowledge:
# The board class represents a game state.
# b.get_legal_moves(): returns a list of all legal moves from this position.
# The format shouldn't matter, but it is (source, destination, ?promotion)
# b.whiteToMove: Boolean value of whether it is white to move or not.
# b.apply_moves(move): apply the move m, returns a new Board containing the state after that move is made
# b.whitePiecesList: A list of all white pieces in tuple format (rank, file, piece). More on 'piece' later
# b.blackPiecesList: self explanatory
# the rank and file shouldn't matter for this, so just use piece[2] to get the piece value
# Board.Board.TYPE_Pawn, Board.Board.TYPE_ROOK.. etc: Constants. 'piece' will be one of those constants
# These can be compared directly: if piece[2] == Board.Board.TYPE_ROOK, then the piece in question is a rook, etc.

# To assess the score at a leaf node, simply add the piece values for each side and find the difference
# The standard agreed upon piece values are:
# Pawns are worth 1 point, Bishops and Knights are worth 3 points, Rooks are worth 5, Queens are worth 9
# Note that the constants are NOT equal to these values
# Positive scores representing white advantage, negative scores representing black, maybe?

# If get_legal_moves() returns an empty list, that means the game is over.
# Use b.white_in_check() or b.black_in_check() depending on who is to move.
# If it returns true, the other side has won. Otherwise, it is a draw.
# e.g. :
# b.whiteToMove == True
# b.get_legal_moves == []
# b.white_in_check == True
# this means black has won
# obviously, a finished game is a leaf node, and the result supersedes the material score.

#next_move should simply return whichever move (from get_legal_moves) is judged to be best.

    def next_move(self, b : Board.Board, search_depth = 5) :
        pass