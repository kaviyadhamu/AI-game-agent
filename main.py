# main.py
import time
from board import create_board, print_board, valid_moves, make_move, game_over, score, BLACK, WHITE
from ai_agent import get_best_move

AI_PLAYER = BLACK
HUMAN_PLAYER = WHITE

def human_turn(board):
    moves = valid_moves(board, HUMAN_PLAYER)
    if not moves:
        print("Human has no valid moves and must pass.")
        return board, False  # pass
    print("Your valid moves:", moves)
    while True:
        try:
            raw = input("Enter your move as 'x y' (e.g. 2 3): ").strip()
            if raw.lower() in ("q", "quit", "exit"):
                print("Quitting game.")
                exit(0)
            x_str, y_str = raw.split()
            x, y = int(x_str), int(y_str)
        except Exception:
            print("Invalid input format. Try again.")
            continue
        if (x, y) in moves:
            new_board = make_move(board, x, y, HUMAN_PLAYER)
            return new_board, True
        else:
            print("Illegal move. Choose one of:", moves)


def ai_turn(board, depth=4):
    move, nodes = get_best_move(board, AI_PLAYER, depth=depth)
    if move is None:
        print("AI has no valid moves and must pass.")
        return board, False, nodes
    x, y = move
    print(f"AI is thinking (depth={depth})... nodes explored: {nodes}")
    # optional small pause for realism
    time.sleep(0.3)
    new_board = make_move(board, x, y, AI_PLAYER)
    print(f"AI plays: ({x}, {y})")
    return new_board, True, nodes


def main():
    print("Othello (Reversi) - Console")
    print("You are WHITE (W). AI is BLACK (B).")
    print("Enter moves as: x y  (or 'q' to quit).")

    board = create_board()
    print_board(board)

    # difficulty
    while True:
        try:
            depth = int(input("Choose AI search depth (recommended 3-5). Enter depth: ").strip())
            if depth < 1:
                print("Depth must be >= 1.")
                continue
            break
        except Exception:
            print("Invalid. Enter an integer depth (e.g., 4).")

    turn = BLACK  # black moves first in Othello
    passes = 0
    total_nodes = 0

    while not game_over(board):
        if turn == HUMAN_PLAYER:
            board, moved = human_turn(board)
            if moved:
                passes = 0
            else:
                passes += 1
            print_board(board)
            turn = AI_PLAYER
        else:
            board, moved, nodes = ai_turn(board, depth=depth)
            total_nodes += nodes
            if moved:
                passes = 0
            else:
                passes += 1
            print_board(board)
            turn = HUMAN_PLAYER

        # if both players passed consecutively, game ends
        if passes >= 2:
            break

    bscore, wscore = score(board)
    print("Game over.")
    print(f"Final score -> BLACK (AI): {bscore}  WHITE (You): {wscore}")
    if bscore > wscore:
        print("AI (Black) wins.")
    elif wscore > bscore:
        print("You (White) win. Congrats!")
    else:
        print("It's a tie!")
    print(f"Total nodes explored by AI across game (approx): {total_nodes}")


if __name__ == "__main__":
    main()
