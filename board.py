# board.py
SIZE = 8  # 8x8 board

EMPTY = 0
BLACK = 1   # AI (by default)
WHITE = -1  # Human (by default)

DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1),  (1, 0), (1, 1)
]


def create_board():
    """Create a new Othello board with the starting 4 pieces."""
    board = [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]
    board[3][3], board[4][4] = WHITE, WHITE
    board[3][4], board[4][3] = BLACK, BLACK
    return board


def print_board(board):
    """Print the current board state to console."""
    print("\n  " + " ".join(str(i) for i in range(SIZE)))
    for y in range(SIZE):
        print(y, end=" ")
        for x in range(SIZE):
            cell = board[y][x]
            if cell == BLACK:
                print("B", end=" ")
            elif cell == WHITE:
                print("W", end=" ")
            else:
                print(".", end=" ")
        print()
    print()


def in_bounds(x, y):
    return 0 <= x < SIZE and 0 <= y < SIZE


def valid_moves(board, player):
    """Return a list of all valid moves for a player as (x,y) tuples."""
    moves = []
    for y in range(SIZE):
        for x in range(SIZE):
            if board[y][x] != EMPTY:
                continue
            if can_flip(board, x, y, player):
                moves.append((x, y))
    return moves


def can_flip(board, x, y, player):
    """Check if placing a piece at (x, y) flips at least one opponent piece."""
    opponent = -player
    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        found_opponent = False
        while in_bounds(nx, ny) and board[ny][nx] == opponent:
            nx += dx
            ny += dy
            found_opponent = True
        if found_opponent and in_bounds(nx, ny) and board[ny][nx] == player:
            return True
    return False


def make_move(board, x, y, player):
    """Place a piece at (x, y) and flip opponent pieces. Returns new board."""
    opponent = -player
    new_board = [row[:] for row in board]
    new_board[y][x] = player

    for dx, dy in DIRECTIONS:
        nx, ny = x + dx, y + dy
        flips = []
        while in_bounds(nx, ny) and new_board[ny][nx] == opponent:
            flips.append((nx, ny))
            nx += dx
            ny += dy
        if in_bounds(nx, ny) and new_board[ny][nx] == player:
            for fx, fy in flips:
                new_board[fy][fx] = player

    return new_board


def game_over(board):
    """Game over when neither player has any valid moves."""
    return not valid_moves(board, BLACK) and not valid_moves(board, WHITE)


def score(board):
    """Return a tuple (black_score, white_score)."""
    black = sum(row.count(BLACK) for row in board)
    white = sum(row.count(WHITE) for row in board)
    return black, white
