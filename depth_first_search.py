# N-Queens problem using Depth First Search algorithm

import time
import sys

class NQueensDFS:

    def __init__(self, n):
        self.n = n

        # create a chessboard of size n x n
        # board[row] = column position of queen
        self.board = [-1] * n

        # store all solutions
        self.solutions = []

        # start time
        self.start_time = 0

        # end time
        self.end_time = 0

        # store memory size used by the solution
        self.memory = 0

    # Check whether placing a queen is safe
    def is_safe(self, row, col):

        # Check all previous rows
        for previous_row in range(row):

            previous_col = self.board[previous_row]

            # Same column conflict
            if previous_col == col:
                return False

            # Diagonal conflict
            if abs(previous_row - row) == abs(previous_col - col):
                return False

        return True

    # Depth First Search with Backtracking
    def dfs(self, row):
        
        # Base case:
        # All queens successfully placed
        if row == self.n:
        
            # Save a copy of the solution
            self.solutions.append(self.board.copy())

            return

        # Try every column in current row
        for col in range(self.n):

            # Check if safe to place queen
            if self.is_safe(row, col):

                # Place queen
                self.board[row] = col

                # Recurse to next row
                self.dfs(row + 1)

                # Backtrack
                self.board[row] = -1

    # Print chessboard
    def print_board(self, solution):

        for row in range(self.n):

            line = ""

            for col in range(self.n):

                if solution[row] == col:
                    line += "Q "
                else:
                    line += ". "

            print(line)

        print()

    # Solve N-Queens
    def solve(self):

        self.start_time = time.time()
        self.dfs(0)
        self.end_time = time.time()

        print(f"\nN: {self.n}\n")
        print(f"Number of Solutions: {len(self.solutions)}\n")
        print(f"Time Taken (seconds): {self.end_time - self.start_time} seconds\n")
        
        memory_size = sys.getsizeof(self.solutions)

        for item in self.solutions:
            memory_size += sys.getsizeof(item)

        print(f"Memory Size Used (bytes): {memory_size} bytes\n")

        '''
        for index, solution in enumerate(self.solutions):

            print(f"Solution {index + 1}:")
            self.print_board(solution)
        '''

# Main program (Entry point to the program)
if __name__ == "__main__":

    N = int(input("Enter value of N: "))

    solver = NQueensDFS(N)

    solver.solve()
