# ai_agent.py
import math
from board import BLACK, WHITE, EMPTY, valid_moves, make_move, game_over, score

# Node counter for diagnostics
NODE_COUNTER = 0

# Positional weights - common Othello heuristic (corners highly valuable)
POSITION_WEIGHTS = [
    [100, -20, 10, 5, 5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10, 5, 5, 10, -20, 100],
]


def evaluate(board, player):
    """
    Heuristic evaluation for board from `player` perspective (player is BLACK or WHITE).
    Higher is better for `player`.
    Combines:
      - Weighted positional score
      - Piece difference
      - Mobility (number of moves)
    """
    # positional weight
    pos_score = 0
    black_count = 0
    white_count = 0
    for y in range(8):
        for x in range(8):
            if board[y][x] == BLACK:
                pos_score += POSITION_WEIGHTS[y][x]
                black_count += 1
            elif board[y][x] == WHITE:
                pos_score -= POSITION_WEIGHTS[y][x]
                white_count += 1

    # piece difference
    piece_diff = black_count - white_count  # positive = good for BLACK

    # mobility
    black_moves = len(valid_moves(board, BLACK))
    white_moves = len(valid_moves(board, WHITE))
    mobility = 0
    if black_moves + white_moves != 0:
        mobility = 100 * (black_moves - white_moves) / (black_moves + white_moves)

    # Combine with weights (these weights are tunable)
    # We compute value as positive = good for BLACK. For `player` we return value * player
    value_for_black = (10 * piece_diff) + (1 * pos_score) + (1 * mobility)
    return value_for_black * player  # if player is WHITE (-1) it inverses


def alphabeta(board, depth, alpha, beta, maximizing_player):
    """
    Classic alphabeta returning numeric evaluation.
    maximizing_player is BLACK (1) or WHITE (-1) indicating who is to move.
    """
    global NODE_COUNTER
    NODE_COUNTER += 1

    # terminal or depth 0
    if depth == 0 or game_over(board):
        # evaluation from the perspective of the player who is to move (maximizing_player)
        return evaluate(board, maximizing_player)

    moves = valid_moves(board, maximizing_player)
    if not moves:
        # No move available: pass to opponent (note: pass counts as a ply)
        return alphabeta(board, depth - 1, alpha, beta, -maximizing_player)

    if maximizing_player == BLACK:
        value = -math.inf
        for (x, y) in moves:
            child = make_move(board, x, y, maximizing_player)
            val = alphabeta(child, depth - 1, alpha, beta, -maximizing_player)
            value = max(value, val)
            alpha = max(alpha, value)
            if alpha >= beta:
                break  # beta cut-off
        return value
    else:
        value = math.inf
        for (x, y) in moves:
            child = make_move(board, x, y, maximizing_player)
            val = alphabeta(child, depth - 1, alpha, beta, -maximizing_player)
            value = min(value, val)
            beta = min(beta, value)
            if alpha >= beta:
                break  # alpha cut-off
        return value


def get_best_move(board, player, depth=4):
    """
    Return best move (x,y) for `player` using alphabeta search with given depth.
    Also returns diagnostics: nodes_explored.
    """
    global NODE_COUNTER
    NODE_COUNTER = 0

    moves = valid_moves(board, player)
    if not moves:
        return None, 0  # no move available

    best_move = None
    if player == BLACK:
        best_val = -math.inf
        alpha = -math.inf
        beta = math.inf
        for (x, y) in moves:
            child = make_move(board, x, y, player)
            val = alphabeta(child, depth - 1, alpha, beta, -player)
            if val > best_val:
                best_val = val
                best_move = (x, y)
            alpha = max(alpha, best_val)
    else:
        best_val = math.inf
        alpha = -math.inf
        beta = math.inf
        for (x, y) in moves:
            child = make_move(board, x, y, player)
            val = alphabeta(child, depth - 1, alpha, beta, -player)
            if val < best_val:
                best_val = val
                best_move = (x, y)
            beta = min(beta, best_val)

    return best_move, NODE_COUNTER
