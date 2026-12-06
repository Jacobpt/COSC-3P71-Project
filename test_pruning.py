from Chess import Board
from Chess import AlphaBetaEngine
import time

engine = AlphaBetaEngine.AlphaBetaEngine()

minimax_nodes = 0
alpha_beta_nodes = 0


def minimax(b, depth):
    global minimax_nodes
    minimax_nodes += 1

    moves = b.get_legal_moves()

    if depth == 0 or not moves:
        return engine.alpha_beta(
            b, 0, float('-inf'), float('inf')
        )

    scores = []

    for move in moves:
        scores.append(minimax(b.apply_move(move), depth - 1))

    if b.whiteToMove:
        return max(scores)
    else:
        return min(scores)


class CountingEngine(AlphaBetaEngine.AlphaBetaEngine):

    def alpha_beta(self, b, depth, alpha, beta):
        global alpha_beta_nodes
        alpha_beta_nodes += 1

        return super().alpha_beta(b, depth, alpha, beta)


b = Board.Board()
counting_engine = CountingEngine()

for depth in [1, 2, 3]:
    minimax_nodes = 0
    alpha_beta_nodes = 0

    start = time.perf_counter()
    minimax_score = minimax(b, depth)
    minimax_time = time.perf_counter() - start

    start = time.perf_counter()
    alpha_beta_score = counting_engine.alpha_beta(
        b, depth, float('-inf'), float('inf')
    )
    alpha_beta_time = time.perf_counter() - start

    print("\nDepth:", depth)
    print("Minimax score:", minimax_score)
    print("Alpha-beta score:", alpha_beta_score)
    print("Minimax nodes:", minimax_nodes)
    print("Alpha-beta nodes:", alpha_beta_nodes)
    print("Minimax time:", round(minimax_time, 4))
    print("Alpha-beta time:", round(alpha_beta_time, 4))
    print("Matching scores:", minimax_score == alpha_beta_score)

    reduction = (1 - alpha_beta_nodes / minimax_nodes) * 100
    print("Node reduction:", round(reduction, 2), "%")