import random
import pickle
import os
#python3 ~/Desktop/tic_tac_toe_qlearn.py
class QLearningTicTacToe:
    def __init__(self):
        self.q_table = {}
        self.alpha = 0.3  # learning rate
        self.gamma = 0.9  # discount factor
        self.epsilon = 0.2  # exploration rate
        self.load_q_table()

    def load_q_table(self):
        if os.path.exists('q_table.pkl'):
            with open('q_table.pkl', 'rb') as f:
                self.q_table = pickle.load(f)

    def save_q_table(self):
        with open('q_table.pkl', 'wb') as f:
            pickle.dump(self.q_table, f)

    def get_state(self, board):
        return tuple(tuple(row) for row in board)

    def available_moves(self, board):
        return [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']

    def choose_action(self, board):
        state = self.get_state(board)
        if random.random() < self.epsilon:
            return random.choice(self.available_moves(board))
        q_values = self.q_table.get(state, {})
        if not q_values:
            return random.choice(self.available_moves(board))
        max_q = max(q_values.values())
        best_moves = [move for move, q in q_values.items() if q == max_q]
        return random.choice(best_moves)

    def update_q(self, state, action, reward, next_state, done):
        q_values = self.q_table.setdefault(state, {})
        old_q = q_values.get(action, 0)
        next_max = 0
        if not done:
            next_qs = self.q_table.get(next_state, {})
            if next_qs:
                next_max = max(next_qs.values())
        new_q = old_q + self.alpha * (reward + self.gamma * next_max - old_q)
        q_values[action] = new_q

    def reset(self):
        self.save_q_table()


def print_board(board):
    for row in board:
        print(' | '.join(row))
        print('-' * 5)

def check_winner(board):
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

def main():
    ai = QLearningTicTacToe()
    while True:
        board = [[' ' for _ in range(3)] for _ in range(3)]
        state_history = []
        action_history = []
        print("Welcome to Tic Tac Toe! You are X, AI is O.")
        print_board(board)
        turn = 'X'
        while True:
            if turn == 'X':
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
            else:
                state = ai.get_state(board)
                move = ai.choose_action(board)
                board[move[0]][move[1]] = 'O'
                state_history.append(state)
                action_history.append(move)
                print("AI played:")
            print_board(board)
            winner = check_winner(board)
            if winner or is_full(board):
                if winner == 'O':
                    print("AI wins!")
                    reward = 1
                elif winner == 'X':
                    print("You win!")
                    reward = -1
                else:
                    print("It's a tie!")
                    reward = 0
                # Update Q-table for all moves made by AI
                for i in range(len(state_history)):
                    s = state_history[i]
                    a = action_history[i]
                    next_s = ai.get_state(board) if i == len(state_history) - 1 else state_history[i+1]
                    done = (i == len(state_history) - 1)
                    r = reward if done else 0
                    ai.update_q(s, a, r, next_s, done)
                break
            turn = 'O' if turn == 'X' else 'X'
        play_again = input("Play again? (y/n): ").strip().lower()
        if play_again != 'y':
            ai.reset()
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
