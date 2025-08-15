import math
import sys

# Function to display the board
def show_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print("\n")

# Check if a player has won
def check_winner(board):
    win_combinations = [
        (0,1,2), (3,4,5), (6,7,8),  # rows
        (0,3,6), (1,4,7), (2,5,8),  # columns
        (0,4,8), (2,4,6)            # diagonals
    ]
    for a, b, c in win_combinations:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    return None

# Check if the board is full
def is_draw(board):
    return " " not in board

# Get available moves
def get_moves(board):
    return [i for i, val in enumerate(board) if val == " "]

# Player move
def player_move(board):
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if move in range(9) and board[move] == " ":
                return move
            else:
                print("Invalid move! Try again.")
        except ValueError:
            print("Please enter a number between 1 and 9.")

# Minimax algorithm for AI
def minimax(board, depth, is_max, ai, human):
    winner_check = check_winner(board)
    if winner_check == ai:
        return 10 - depth
    if winner_check == human:
        return depth - 10
    if is_draw(board):
        return 0

    if is_max:
        best_score = -math.inf
        for move in get_moves(board):
            board[move] = ai
            score = minimax(board, depth+1, False, ai, human)
            board[move] = " "
            best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for move in get_moves(board):
            board[move] = human
            score = minimax(board, depth+1, True, ai, human)
            board[move] = " "
            best_score = min(best_score, score)
        return best_score

# AI move
def ai_move(board, ai, human):
    best_score = -math.inf
    best_move = None
    for move in get_moves(board):
        board[move] = ai
        score = minimax(board, 0, False, ai, human)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

# Human vs AI mode
def play_vs_ai():
    board = [" "] * 9
    print("Choose your mark:")
    print("1. X (you start)")
    print("2. O (AI starts)")
    choice = input("Enter 1 or 2: ")
    if choice == "1":
        human = "X"
        ai = "O"
        turn = "human"
    else:
        human = "O"
        ai = "X"
        turn = "ai"

    while True:
        show_board(board)

        if turn == "human":
            move = player_move(board)
            board[move] = human
            turn = "ai"
        else:
            print("AI is thinking...")
            move = ai_move(board, ai, human)
            board[move] = ai
            turn = "human"

        if check_winner(board):
            show_board(board)
            if check_winner(board) == human:
                print("You win! 🎉")
            else:
                print("AI wins! 🤖")
            break
        if is_draw(board):
            show_board(board)
            print("It's a draw!")
            break

# Two-player mode
def play_two_player():
    board = [" "] * 9
    current = "X"
    while True:
        show_board(board)
        print(f"Player {current}'s turn:")
        move = player_move(board)
        board[move] = current
        if check_winner(board):
            show_board(board)
            print(f"Player {current} wins! 🎉")
            break
        if is_draw(board):
            show_board(board)
            print("It's a draw!")
            break
        current = "O" if current == "X" else "X"

# Main menu
def main():
    while True:
        print("==== TIC TAC TOE ====")
        print("1. Play vs AI")
        print("2. Two Players")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            play_vs_ai()
        elif choice == "2":
            play_two_player()
        elif choice == "3":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
