import copy

import numpy as np


#returns true if for the given position, the specified square is targeted by the specified colour
def _under_attack(p, target, white) :
    attacker = Board.COLOUR_WHITE if white else Board.COLOUR_BLACK
    if target == [] : #bug where king can get taken
        return True
    for rank in range(8) :
        for file in range(8) :
            if(p[rank][file] == 22) and target == (6, 4) :
                pass
            if p[rank][file] == attacker + Board.TYPE_PAWN :
                direction = 1 if white else -1
                if ((rank + direction, file - 1) == target) or ((rank + direction, file + 1) == target)  :
                    return True
            elif p[rank][file] == attacker + Board.TYPE_KNIGHT:
                if (rank - 2, file + 1) == target or (rank - 2, file - 1) == target or (rank + 2, file + 1) == target or (rank + 2, file - 1) == target or (rank - 1, file + 2) == target or (rank - 1, file - 2) == target or (rank - 1, file + 2) == target or (rank - 1, file - 2) == target :
                    return True
            #diagonal moves
            if p[rank][file] == attacker + Board.TYPE_QUEEN or p[rank][file] == attacker + Board.TYPE_BISHOP:
                for i in range(rank) :
                    if (rank - i - 1, file - i - 1) == target :
                        return True
                    elif file - i - 1 < 0 or p[rank - i - 1][file - i - 1] :
                        break
                for i in range(rank):
                    if (rank - i - 1, file + i + 1) == target:
                        return True
                    elif file + i + 1 > 7 or p[rank - i - 1][file + i + 1]:
                        break

                for i in range(7 - rank) :
                    if (rank + i + 1, file - i - 1) == target :
                        return True
                    elif file - i - 1 < 0 or p[rank + i + 1][file - i - 1] :
                        break
                for i in range(7 - rank) :
                    if (rank + i + 1, file + i + 1) == target :
                        return True
                    elif file + i + 1 > 7 or p[rank + i + 1][file + i + 1] :
                        break
            if  p[rank][file] == attacker + Board.TYPE_QUEEN or p[rank][file] == attacker + Board.TYPE_ROOK :

                for i in range(rank) :
                    if (rank - i - 1, file) == target :
                        return True
                    elif p[ rank - i - 1][file] :
                        break
                for i in range(7 - rank) :
                    if (rank + i + 1, file) == target :
                        return True
                    elif p[ rank + i + 1][file] :
                        break
                for i in range(file) :
                    if (rank,file - i - 1 ) == target :
                        return True
                    elif p[ rank][file- i - 1] :
                        break
                for i in range(7 - file) :
                    if (rank , file + i + 1 ) == target :
                        return True
                    elif p[ rank][file + i + 1] :
                        break
            elif p[rank][file] == attacker + Board.TYPE_KING :
                if abs(target[0] - rank) <= 1 and abs(target[1] - file) <= 1:
                    return True
    return False

#returns true if tuple (rank, file) is in bounds, false otherwise
def in_bounds(p) :
    if p[0] < 0 or p[0] > 7 or p[1] < 0 or p[1] > 7 :
        return False
    else:
        return True

#Read a FEN position as an 8x8 matrix
def get_position_by_FEN(s):
     output = np.zeros((8, 8))
     ranks = s.split("/")
     for rank in range(8):
         column = 0
         while column < 8 :
             for c in ranks[7 - rank]: #because FEN notation is top to bottom. This way rank number is correct
                 if c.isnumeric() :
                     column += int(c)
                 else :
                     piece = 0
                     if c.isupper() :
                         piece = piece + Board.COLOUR_WHITE
                     else :
                         piece = piece + Board.COLOUR_BLACK
                     c = c.lower()
                     if c == 'p' :
                         piece += Board.TYPE_PAWN
                     elif c == 'n' :
                         piece += Board.TYPE_KNIGHT
                     elif c == 'b' :
                         piece += Board.TYPE_BISHOP
                     elif c == 'r' :
                         piece += Board.TYPE_ROOK
                     elif c == 'q' :
                         piece += Board.TYPE_QUEEN
                     elif c == 'k' :
                         piece += Board.TYPE_KING
                     output[rank][column] = piece
                     column+= 1
     return output


class Board:
#Represents one game state


#Search Forsyth–Edwards Notation if it is unclear how this notation works
    STARTING_POSITION_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"
    STARTING_POSITION = [[20, 18, 19, 22, 21, 19, 18, 20],
    [17, 17, 17, 17, 17, 17, 17, 17],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [9, 9, 9, 9, 9, 9, 9, 9],
    [12, 10, 11, 14, 13, 11, 10, 12]]

# Piece value will be represented bitwise, first three bits indicate piece type, last two indicate colour.
# e.g.  [value] & TYPE_PAWN to check if it is a pawn
# [value] & COLOUR_BLACK to check if it is a black piece
# 0 for an empty square
    TYPE_PAWN = 1
    TYPE_KNIGHT = 2
    TYPE_BISHOP = 3
    TYPE_ROOK = 4
    TYPE_KING = 5
    TYPE_QUEEN = 6
    TYPE = 7

    COLOUR_BLACK = 8
    COLOUR_WHITE = 16
    COLOUR = 24


#by default initiates to starting position
    def __init__(self, position=None, whiteToMove = True, whiteCanLongCastle = None, whiteCanShortCastle = None, blackCanLongCastle = None, blackCanShortCastle = None, lastPawnToMove = -1):
        self.position = position
        if position is None:
            self.position = copy.deepcopy(Board.STARTING_POSITION)

        self.whiteCanLongCastle = whiteCanLongCastle
        self.blackCanLongCastle = blackCanLongCastle
        self.whiteCanShortCastle = whiteCanShortCastle
        self.blackCanShortCastle = blackCanShortCastle

        if whiteCanShortCastle is None:
            self.whiteCanShortCastle = (
            (self.get_piece_chess_notation('e', 1)) == Board.TYPE_KING + Board.COLOUR_WHITE and
            (self.get_piece_chess_notation('h', 1)) == Board.TYPE_ROOK + Board.COLOUR_WHITE)

        if whiteCanLongCastle is None:
            self.whiteCanLongCastle = (
            (self.get_piece_chess_notation('e', 1)) == Board.TYPE_KING + Board.COLOUR_WHITE and
            (self.get_piece_chess_notation('a', 1)) == Board.TYPE_ROOK + Board.COLOUR_WHITE)

        if blackCanShortCastle is None:
            self.blackCanShortCastle = (
            (self.get_piece_chess_notation('e', 8)) == Board.TYPE_KING + Board.COLOUR_BLACK and
            (self.get_piece_chess_notation('h', 8)) == Board.TYPE_ROOK + Board.COLOUR_BLACK)

        if blackCanLongCastle is None:
            self.blackCanLongCastle = (
            (self.get_piece_chess_notation('e', 8)) == Board.TYPE_KING + Board.COLOUR_BLACK and
            (self.get_piece_chess_notation('a', 8)) == Board.TYPE_ROOK + Board.COLOUR_BLACK )


        self.whiteToMove = whiteToMove
        self.lastPawnTwoMove = lastPawnToMove #for keeping track of en passant
        self.blackPiecesList = []
        self.whitePiecesList = []
        self.whiteKingLocation = []
        self.blackKingLocation = []
        self.legalMoves = []
        self._find_pieces()
        self._generate_legal_moves()
        #check for insufficient checkmating material
        self.insufficient_material = True
        for piece in self.blackPiecesList :
            threepoint = False #two bishops/knights, or one of any other piece is sufficient
            if piece[2] == Board.TYPE_PAWN or piece[2] == Board.TYPE_ROOK or piece[2] == Board.TYPE_QUEEN:
                self.insufficient_material = False
            if piece[2] == Board.TYPE_KNIGHT or piece[2] == Board.TYPE_BISHOP:
                if threepoint :
                    self.insufficient_material = False
                else :
                    threepoint = True
        for piece in self.whitePiecesList :
            threepoint = False #two bishops/knights, or one of any other piece is sufficient
            if piece[2] == Board.TYPE_PAWN or piece[2] == Board.TYPE_ROOK or piece[2] == Board.TYPE_QUEEN:
                self.insufficient_material = False
            if piece[2] == Board.TYPE_KNIGHT or piece[2] == Board.TYPE_BISHOP:
                if threepoint :
                    self.insufficient_material = False
                else :
                    threepoint = True
        if self.insufficient_material :
            self.legalMoves = []

        if self.whiteToMove and self.whiteKingLocation == [] or not self.whiteToMove and self.blackKingLocation == [] :
            self.legalMoves = []



#Find all pieces on the board, and populate blackPieces, whitePieces, blackKingLocation, whiteKingLocation:
# (rank, file, value)
# (value refers to the number corresponding to the piece, not the in game value. See constants.)
    def _find_pieces(self) :
        for rank in range(8) :
            for file in range(8) :
                piece = self.get_piece((rank, file))
                if piece & Board.COLOUR == Board.COLOUR_BLACK:
                    self.blackPiecesList.append((rank, file, piece & Board.TYPE))
                    if piece & Board.TYPE == Board.TYPE_KING :
                        self.blackKingLocation = (rank, file)
                elif piece & Board.COLOUR == Board.COLOUR_WHITE:
                    self.whitePiecesList.append((rank, file, piece & Board.TYPE))
                    if piece & Board.TYPE == Board.TYPE_KING :
                        self.whiteKingLocation = (rank, file)

#populate list of legal moves
    def _generate_legal_moves(self):
        output = []
        friendly = (Board.COLOUR_WHITE if self.whiteToMove else Board.COLOUR_BLACK)
        enemy = (Board.COLOUR_WHITE if not self.whiteToMove else Board.COLOUR_BLACK)
        for piece in (self.blackPiecesList if not self.whiteToMove else self.whitePiecesList):
            if piece[2] == Board.TYPE_PAWN:
                # target square for advancing by one
                direction = (1 if self.whiteToMove else -1)
                advanceOne = (piece[0] + direction, piece[1])
                if self.get_piece(advanceOne) == 0 and self._check_legality(piece[:2], advanceOne):
                    if advanceOne[0] == (7 if self.whiteToMove else 0):  # promotions
                        output.append((piece[:2], advanceOne, Board.TYPE_QUEEN))
                        output.append((piece[:2], advanceOne, Board.TYPE_ROOK))
                        output.append((piece[:2], advanceOne, Board.TYPE_KNIGHT))
                        output.append((piece[:2], advanceOne, Board.TYPE_BISHOP))
                    else:
                        output.append((piece[:2], advanceOne))
                # advancing by two
                if piece[0] == (1 if self.whiteToMove else 6):
                    advanceTwo = (piece[0] + (2 * direction), piece[1])
                    if self.get_piece(advanceTwo) == 0 and self._check_legality(piece[:2], advanceTwo):
                        output.append((piece[:2], advanceTwo))
                # capturing
                if (self.get_piece((piece[0] + direction, piece[1] - 1)) & Board.COLOUR == enemy and
                    self._check_legality(piece[:2], (piece[0] + direction, piece[1] - 1))):
                    target = (piece[0] + direction, piece[1] - 1)
                    if target[0] == (7 if self.whiteToMove else 0 ): #promotions
                        output.append((piece[:2], target, Board.TYPE_QUEEN))
                        output.append((piece[:2], target, Board.TYPE_KNIGHT))
                        output.append((piece[:2], target, Board.TYPE_ROOK))
                        output.append((piece[:2], target, Board.TYPE_BISHOP))
                    else:
                        output.append((piece[:2], target))
                if (self.get_piece((piece[0] + direction, piece[1] + 1)) & Board.COLOUR == enemy and
                    self._check_legality(piece[:2], (piece[0] + direction, piece[1] + 1))):
                    target = (piece[0] + direction, piece[1] + 1)
                    if target[0] == (7 if self.whiteToMove else 0 ): #promotions
                        output.append((piece[:2], target, Board.TYPE_QUEEN))
                        output.append((piece[:2], target, Board.TYPE_KNIGHT))
                        output.append((piece[:2], target, Board.TYPE_ROOK))
                        output.append((piece[:2], target, Board.TYPE_BISHOP))
                    else:
                        output.append((piece[:2], target))
                #en passant
                if (abs(self.lastPawnTwoMove - piece[1]) == 1 and piece[0] == (4 if self.whiteToMove else 3) and
                self._check_legality((piece[0], self.lastPawnTwoMove), (piece[0] + direction, self.lastPawnTwoMove), piece[:2], (piece[0] + direction, self.lastPawnTwoMove)))  :
                    output.append((piece[:2], (piece[0] + direction, self.lastPawnTwoMove)))
            elif piece[2] ==  Board.TYPE_KNIGHT :
                for target in [
                    (piece[0] - 2, piece[1] -1),
                    (piece[0] - 2, piece[1] + 1),
                    (piece[0] + 2, piece[1] - 1),
                    (piece[0] + 2, piece[1] + 1),
                    (piece[0] - 1, piece[1] - 2),
                    (piece[0] - 1, piece[1] + 2),
                    (piece[0] + 1, piece[1] - 2),
                    (piece[0] + 1, piece[1] + 2),
                    ] :
                    #if in bounds, legal, and not blocked by a friendly piece
                    if in_bounds(target) and self._check_legality(piece[:2], target) and self.get_piece(target) & Board.COLOUR != friendly :
                        output.append((piece[:2], target))
            if piece[2] == Board.TYPE_BISHOP or piece[2] == Board.TYPE_QUEEN :
                for i in range(piece[0]):
                    target = (piece[0] - i - 1, piece[1] - i - 1)
                    if not in_bounds(target) or self.get_piece(target) & Board.COLOUR == friendly :
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy :
                        break
                for i in range(piece[0]):
                    target = (piece[0] - i - 1, piece[1] + i + 1)
                    if not in_bounds(target) or self.get_piece(target) & Board.COLOUR == friendly :
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy :
                        break
                for i in range(7 - piece[0]):
                    target = (piece[0] + i + 1, piece[1] + i + 1)
                    if not in_bounds(target) or self.get_piece(target) & Board.COLOUR == friendly :
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy :
                        break
                for i in range(7 - piece[0]):
                    target = (piece[0] + i + 1, piece[1] - i - 1)
                    if not in_bounds(target) or self.get_piece(target) & Board.COLOUR == friendly :
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy :
                        break
            if piece[2] == Board.TYPE_ROOK or piece[2] == Board.TYPE_QUEEN :
                for i in range(piece[0]) :
                    target = (piece[0] - i - 1, piece[1])
                    if  self.get_piece(target) & Board.COLOUR == friendly:
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy:
                        break
                for i in range(7 - piece[0]) :
                    target = (piece[0] + i + 1, piece[1])
                    if  self.get_piece(target) & Board.COLOUR == friendly:
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy:
                        break
                for i in range(piece[1]) :
                    target = (piece[0], piece[1] - i - 1)
                    if  self.get_piece(target) & Board.COLOUR == friendly:
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy:
                        break
                for i in range(7 - piece[1]) :
                    target = (piece[0], piece[1] + i + 1)
                    if  self.get_piece(target) & Board.COLOUR == friendly:
                        break
                    elif self._check_legality(piece[:2], target):
                        output.append((piece[:2], target))
                    if self.get_piece(target) & Board.COLOUR == enemy:
                        break
            if piece[2] == Board.TYPE_KING :
                for target in [
                (piece[0] - 1, piece[1] -1),
                (piece[0] - 1, piece[1]),
                (piece[0] - 1, piece[1] + 1),
                (piece[0], piece[1] + 1),
                (piece[0] + 1, piece[1] + 1),
                (piece[0] + 1, piece[1]),
                (piece[0] + 1, piece[1] - 1),
                (piece[0], piece[1] - 1)
                ] :
                    if in_bounds(target) and self.get_piece(target) & Board.COLOUR != friendly and not _under_attack(self.position, target, not self.whiteToMove) :
                        output.append((piece[:2], target))
        #check short castling
        castle_rank = 0 if self.whiteToMove else 7
        if self.whiteCanShortCastle if self.whiteToMove else self.blackCanShortCastle:
            if( not _under_attack(self.position,( castle_rank, 4), not self.whiteToMove) and
            not _under_attack(self.position,(castle_rank, 5), not self.whiteToMove) and
            self.get_piece((castle_rank, 5)) == 0 and
            not _under_attack(self.position, (castle_rank, 6), not self.whiteToMove) and
            self.get_piece((castle_rank, 6)) == 0 ):
                output.append(((castle_rank, 4), (castle_rank, 7)))

        if self.whiteCanLongCastle if self.whiteToMove else self.blackCanShortCastle:
            if( not _under_attack(self.position,(castle_rank, 4), not self.whiteToMove) and
            not _under_attack(self.position,(castle_rank, 3), not self.whiteToMove) and
            self.get_piece((castle_rank, 3)) == 0 and
            not _under_attack(self.position,(castle_rank, 2), not self.whiteToMove) and
            self.get_piece((castle_rank, 2)) == 0 and
            not _under_attack(self.position,(castle_rank, 1), not self.whiteToMove) and
            self.get_piece((castle_rank, 1)) == 0):
                output.append(((castle_rank, 4), (castle_rank, 0)))
        self.legalMoves = output


#this exists just for readability, so you can write in typical chess notation
#e.g. get_piece_chess_notation('a', 4) to get the contents of a4
    def get_piece_chess_notation(self, file, rank):
        file_num = ord(file.lower()) - ord('a')
        return self.position[rank - 1][file_num]

#pass a tuple (rank, file). Returns contents of that position in self.position.
#Zero indexed. Note that the order is opposite to typical chess notation (so a5 is (4, 0) not (0, 4))
#returns zero if out of bounds
    def get_piece(self, p):
        if not in_bounds(p) :
            return 0
        return self.position[p[0]][p[1]]

#returns list of legal moves
#format: ((sourcerank, sourcefile), (destinationrank, destinationfile), ?Promotion )
    def get_legal_moves(self):
        return self.legalMoves

#return the new Board after applying the move specified in the tuple. Return none if invalid.
    def apply_move(self, m) :
        if not m in self.legalMoves:
            print("Illegal move played")
            return None

        newPosition = copy.deepcopy(self.position)
        newWhiteCanShortCastle = self.whiteCanShortCastle
        newWhiteCanLongCastle = self.whiteCanLongCastle
        newBlackCanShortCastle = self.blackCanShortCastle
        newBlackCanLongCastle = self.blackCanLongCastle
        newLastPawnTwoMove = 0
        moving_piece = newPosition[m[0][0]][m[0][1]]
        castle_rank = 0 if self.whiteToMove else 7
        #en passant
        if (self.get_piece(m[0]) & Board.TYPE == Board.TYPE_PAWN and abs(m[0][1] - self.lastPawnTwoMove) == 1 and
        m[1][1] == self.lastPawnTwoMove and m[0][0] == (4 if self.whiteToMove else 3)) :
            newPosition[(4 if self.whiteToMove else 3)][self.lastPawnTwoMove] = 0 #capture pawn
            newPosition[m[1][0]][m[1][1]] = moving_piece
            newPosition[m[0][0]][m[0][1]] = 0
        #castling (remember that it's already checked for legality)
        #short castle
        elif (self.whiteCanShortCastle if self.whiteToMove else self.blackCanShortCastle) and m[0] == (castle_rank, 4) and m[1] == (castle_rank, 7):
            newPosition[castle_rank][6] = moving_piece
            newPosition[castle_rank][5] = newPosition[castle_rank][7]
            newPosition[castle_rank][7] = 0
            newPosition[castle_rank][4] = 0
            if self.whiteToMove:
                newWhiteCanLongCastle = False
                newWhiteCanShortCastle = False
            else :
                newBlackCanLongCastle = False
                newBlackCanShortCastle = False
        #long castle
        elif (self.whiteCanLongCastle if self.whiteToMove else self.blackCanLongCastle) and m[0] == (castle_rank, 4) and m[1] == (castle_rank, 0):
            newPosition[castle_rank][2] = moving_piece
            newPosition[castle_rank][3] = newPosition[castle_rank][0]
            newPosition[castle_rank][0] = 0
            newPosition[castle_rank][4] = 0
            if self.whiteToMove:
                newWhiteCanLongCastle = False
                newWhiteCanShortCastle = False
            else:
                newBlackCanLongCastle = False
                newBlackCanShortCastle = False

        else :
            #update castling rights
            if(m[0] == (0,0) or m[0] == (0,4) or m[1] == (0,0)) :
                newWhiteCanLongCastle = False
            if(m[0] == (0,7) or m[0] == (0,4) or m[1] == (0,7)) :
                newWhiteCanShortCastle = False
            if (m[0] == (7, 0) or m[0] == (7, 4) or m[1] == (7, 0)):
                newBlackCanLongCastle = False
            if (m[0] == (7, 7) or m[0] == (7, 4) or m[1] == (7, 7)):
                newBlackCanShortCastle = False
            #update en passant file
            if moving_piece & Board.TYPE == Board.TYPE_PAWN and abs(m[0][0] - m[1][0]) == 2 :
                newLastPawnTwoMove = m[0][1]
            #apply promotion
            if moving_piece & Board.TYPE == Board.TYPE_PAWN and m[1][0] == 7 if self.whiteToMove else 0:
                newPosition[m[1][0]][m[1][1]] = m[2] + Board.COLOUR_WHITE if self.whiteToMove else Board.COLOUR_BLACK
            else :
                newPosition[m[1][0]][m[1][1]] = moving_piece
            newPosition[m[0][0]][m[0][1]] = 0
        return Board(newPosition, not self.whiteToMove, newWhiteCanLongCastle, newWhiteCanShortCastle, newBlackCanLongCastle, newBlackCanShortCastle, newLastPawnTwoMove)

#return a string with an ASCII representation of the board.
#If 'forBlack', print the board upside down ie from blacks perspective
    def printBoard(self, forBlack =False):
        rankrange = range(8) if forBlack else list(reversed(range(8)))
        columnrange = list(reversed(range(8))) if forBlack else range(8)
        s = ""
        for rank in rankrange :
            for column in columnrange :
                piece = self.position[rank][column]
                if piece == Board.TYPE_PAWN | Board.COLOUR_WHITE :
                    s += '♙\t'
                elif piece == Board.TYPE_KNIGHT | Board.COLOUR_WHITE :
                    s += '♘\t'
                elif piece == Board.TYPE_BISHOP | Board.COLOUR_WHITE :
                    s += '♗\t'
                elif piece == Board.TYPE_ROOK | Board.COLOUR_WHITE :
                    s += '♖\t'
                elif piece == Board.TYPE_QUEEN | Board.COLOUR_WHITE :
                    s += '♕\t'
                elif piece == Board.TYPE_KING | Board.COLOUR_WHITE :
                    s += '♔\t'
                elif piece == Board.TYPE_PAWN | Board.COLOUR_BLACK:
                    s += '♟\t'
                elif piece == Board.TYPE_KNIGHT | Board.COLOUR_BLACK:
                    s += '♞\t'
                elif piece == Board.TYPE_BISHOP | Board.COLOUR_BLACK:
                    s += '♝\t'
                elif piece == Board.TYPE_ROOK | Board.COLOUR_BLACK:
                    s += '♜\t'
                elif piece == Board.TYPE_QUEEN | Board.COLOUR_BLACK:
                    s += '♛\t'
                elif piece == Board.TYPE_KING | Board.COLOUR_BLACK:
                    s += '♚\t'
                else :
                    s += ' \t'
            s += '\n'
        return s

    #helper function, moves piece, then checks if the king is in check.
    def _check_legality(self, source, dest, source2 = None, dest2 = None):
        if(len(source) < 2) :
            pass
        if not in_bounds(source) or not in_bounds(dest) :
            return False
        tempPosition = copy.deepcopy(self.position)
        temppiece = tempPosition[source[0]][source[1]]
        tempPosition[source[0]][source[1]] = 0
        tempPosition[dest[0]][dest[1]] = temppiece
        if source2 is not None :
            temppiece = tempPosition[source2[0]][source2[1]]
            tempPosition[source2[0]][source2[1]] = 0
            tempPosition[dest2[0]][dest2[1]] = temppiece
        return not _under_attack(tempPosition, (self.whiteKingLocation if self.whiteToMove else self.blackKingLocation),  not self.whiteToMove)


    #insufficient material is there to prevent a situation where capturing a piece with check would count as a win
    #if there is insufficient material after the capture
    def white_in_check(self):
        if self.whiteKingLocation == [] or (not self.insufficient_material and (self.position, self.whiteKingLocation, False)) :
            return True
        return False

    def black_in_check(self):
        if self.blackKingLocation == [] or(not self.insufficient_material and _under_attack(self.position, self.blackKingLocation, True)) :
            return True
        return False