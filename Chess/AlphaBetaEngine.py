from Chess import ChessPlayer
from Chess import Board


class AlphaBetaEngine(ChessPlayer.ChessPlayer):

    def evaluate(self, b):
        piece_values = {
            Board.Board.TYPE_PAWN: 1,
            Board.Board.TYPE_KNIGHT: 3,
            Board.Board.TYPE_BISHOP: 3,
            Board.Board.TYPE_ROOK: 5,
            Board.Board.TYPE_QUEEN: 9,
            Board.Board.TYPE_KING: 0
        }

        white_score = 0
        black_score = 0

        for piece in b.whitePiecesList:
            white_score += piece_values[piece[2]]

        for piece in b.blackPiecesList:
            black_score += piece_values[piece[2]]

        return white_score - black_score

    def alpha_beta(self, b, depth, alpha, beta):
        moves = b.get_legal_moves()

        # Check if the game is over
        if not moves:
            if b.whiteToMove:
                # Workaround for white_in_check() bug
                if b.whiteKingLocation == [] or (
                    not b.insufficient_material and
                    Board._under_attack(
                        b.position, b.whiteKingLocation, False
                    )
                ):
                    return -10000
            elif b.black_in_check():
                return 10000

            return 0

        # Evaluate the board at the depth limit
        if depth <= 0:
            return self.evaluate(b)

        # White is MAX
        if b.whiteToMove:
            best_score = float('-inf')

            for move in moves:
                score = self.alpha_beta(
                    b.apply_move(move), depth - 1, alpha, beta
                )

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if alpha >= beta:
                    break

        # Black is MIN
        else:
            best_score = float('inf')

            for move in moves:
                score = self.alpha_beta(
                    b.apply_move(move), depth - 1, alpha, beta
                )

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if alpha >= beta:
                    break

        return best_score

    def next_move(self, b: Board.Board, search_depth=2):
        moves = b.get_legal_moves()

        if not moves:
            return None

        best_move = moves[0]
        alpha = float('-inf')
        beta = float('inf')

        best_score = float('-inf') if b.whiteToMove else float('inf')

        for move in moves:
            score = self.alpha_beta(
                b.apply_move(move), search_depth - 1, alpha, beta
            )

            if b.whiteToMove:
                if score > best_score:
                    best_score = score
                    best_move = move

                alpha = max(alpha, best_score)

            else:
                if score < best_score:
                    best_score = score
                    best_move = move

                beta = min(beta, best_score)

        return best_move