# Tic Tac Toe with Minimax AI
#python3 ~/Desktop/tic_tac_toe_minimax.py
def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)

def check_winner(board):
    # Check rows, columns, and diagonals
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != ' ':
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        return board[0][2]
    return None


def is_full(board):
    return all(cell != ' ' for row in board for cell in row)

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == 'O':
        return 1
    elif winner == 'X':
        return -1
    elif is_full(board):
        return 0
    if is_maximizing:
        best_score = -float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'O'
                    score = minimax(board, depth + 1, False)
                    board[i][j] = ' '
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = 'X'
                    score = minimax(board, depth + 1, True)
                    board[i][j] = ' '
                    best_score = min(score, best_score)
        return best_score

def best_move(board):
    best_score = -float('inf')
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                score = minimax(board, 0, False)
                board[i][j] = ' '
                if score > best_score:
                    best_score = score
                    move = (i, j)
    return move

def main():
    while True:
        board = [[' ' for _ in range(3)] for _ in range(3)]
        print("Welcome to Tic Tac Toe! You are X, AI is O.")
        print_board(board)
        while True:
            # Player move
            while True:
                try:
                    move = input("Enter your move as row,col (0-based): ")
                    row, col = map(int, move.split(','))
                    if board[row][col] == ' ':
                        board[row][col] = 'X'
                        break
                    else:
                        print("Cell already taken. Try again.")
                except Exception:
                    print("Invalid input. Try again.")
            print_board(board)
            if check_winner(board):
                print(f"{check_winner(board)} wins!")
                break
            if is_full(board):
                print("It's a tie!")
                break
            # AI move
            ai_move = best_move(board)
            if ai_move:
                board[ai_move[0]][ai_move[1]] = 'O'
                print("AI played:")
                print_board(board)
                if check_winner(board):
                    print(f"{check_winner(board)} wins!")
                    break
                if is_full(board):
                    print("It's a tie!")
                    break
        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
