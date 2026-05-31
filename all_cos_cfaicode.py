from collections import deque
import random

# ==========================================================
# CO1 : STATE SPACE REPRESENTATION
# ==========================================================

class Board:

    def __init__(self):
        self.board = [" " for _ in range(9)]

    def display(self):

        print("\n")

        for i in range(0, 9, 3):

            print(
                self.board[i], "|",
                self.board[i+1], "|",
                self.board[i+2]
            )

            if i < 6:
                print("---------")

        print("\n")

    def available_moves(self):

        return [i for i in range(9)
                if self.board[i] == " "]

    def make_move(self, pos, player):

        if self.board[pos] == " ":
            self.board[pos] = player
            return True

        return False

    def undo_move(self, pos):

        self.board[pos] = " "

    def winner(self):

        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for w in wins:

            if self.board[w[0]] == self.board[w[1]] == self.board[w[2]] != " ":
                return self.board[w[0]]

        return None

    def is_full(self):

        return " " not in self.board


# ==========================================================
# CO2 : BFS SEARCH
# ==========================================================

def bfs_reachable_states(board):

    queue = deque()

    queue.append(board.board.copy())

    visited = set()

    count = 0

    while queue:

        state = queue.popleft()

        state_tuple = tuple(state)

        if state_tuple in visited:
            continue

        visited.add(state_tuple)

        count += 1

        if count > 30:
            break

    return count


# ==========================================================
# CO3 : CSP (LEGAL MOVE CHECKING)
# ==========================================================

class CSPValidator:

    @staticmethod
    def valid_move(board, move):

        if move < 0 or move > 8:
            return False

        if board.board[move] != " ":
            return False

        return True


# ==========================================================
# CO4 : MINIMAX + ALPHA BETA
# ==========================================================

class MinimaxAgent:

    AI = "X"
    HUMAN = "O"

    def evaluate(self, board):

        winner = board.winner()

        if winner == self.AI:
            return 10

        elif winner == self.HUMAN:
            return -10

        return 0

    def minimax(self,
                board,
                depth,
                alpha,
                beta,
                maximizing):

        score = self.evaluate(board)

        if score == 10:
            return score - depth

        if score == -10:
            return score + depth

        if board.is_full():
            return 0

        if maximizing:

            best = -1000

            for move in board.available_moves():

                board.make_move(move, self.AI)

                value = self.minimax(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    False
                )

                board.undo_move(move)

                best = max(best, value)

                alpha = max(alpha, best)

                if beta <= alpha:
                    break

            return best

        else:

            best = 1000

            for move in board.available_moves():

                board.make_move(move, self.HUMAN)

                value = self.minimax(
                    board,
                    depth + 1,
                    alpha,
                    beta,
                    True
                )

                board.undo_move(move)

                best = min(best, value)

                beta = min(beta, best)

                if beta <= alpha:
                    break

            return best

    def best_move(self, board):

        best_value = -1000
        best_move = None

        for move in board.available_moves():

            board.make_move(move, self.AI)

            value = self.minimax(
                board,
                0,
                -1000,
                1000,
                False
            )

            board.undo_move(move)

            if value > best_value:
                best_value = value
                best_move = move

        return best_move


# ==========================================================
# CO5 : UNCERTAINTY REASONING
# ==========================================================

class ProbabilityAnalyzer:

    @staticmethod
    def winning_probability(board):

        empty = board.board.count(" ")

        probability = (9 - empty) / 9

        return round(probability * 100, 2)

    @staticmethod
    def prediction(board):

        p = ProbabilityAnalyzer.winning_probability(board)

        if p < 30:
            return "Game Open"

        elif p < 70:
            return "Balanced Position"

        else:
            return "Endgame Situation"


# ==========================================================
# CO6 : INTEGRATED AI AGENT
# ==========================================================

class IntelligentGameAgent:

    def __init__(self):

        self.board = Board()
        self.ai = MinimaxAgent()

    def explain_state(self):

        print("========== AI ANALYSIS ==========")

        explored = bfs_reachable_states(self.board)

        print("Search States Explored :", explored)

        print(
            "Winning Probability :",
            ProbabilityAnalyzer.winning_probability(
                self.board
            ),
            "%"
        )

        print(
            "Prediction :",
            ProbabilityAnalyzer.prediction(
                self.board
            )
        )

        print("================================")

    def play(self):

        print("\nBOARD GAME PLAYING AGENT")
        print("Human = O")
        print("AI = X")

        while True:

            self.board.display()

            self.explain_state()

            try:

                move = int(
                    input(
                        "Enter your move (0-8): "
                    )
                )

            except:
                print("Invalid Input")
                continue

            if not CSPValidator.valid_move(
                    self.board,
                    move):

                print("Illegal Move")
                continue

            self.board.make_move(move, "O")

            if self.board.winner() == "O":

                self.board.display()
                print("Human Wins")
                break

            if self.board.is_full():

                self.board.display()
                print("Draw")
                break

            ai_move = self.ai.best_move(self.board)

            self.board.make_move(
                ai_move,
                "X"
            )

            print(
                "AI played at position:",
                ai_move
            )

            if self.board.winner() == "X":

                self.board.display()
                print("AI Wins")
                break

            if self.board.is_full():

                self.board.display()
                print("Draw")
                break


# ==========================================================
# MAIN DRIVER
# ==========================================================

if __name__ == "__main__":

    game = IntelligentGameAgent()

    game.play()