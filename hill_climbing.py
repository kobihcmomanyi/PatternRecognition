# N-Queens problem using Hill Climbing algorithm

import random
import time
import sys

class NQueensHillClimbing:

    def __init__(self):
        pass

    # Heuristic function
    def compute_conflicts(self, board):
        """
        Returns number of pairs of queens attacking each other.
        board[i] = column position of queen in row i
        """
        n = len(board)
        conflicts = 0
    
        for i in range(n):
            for j in range(i + 1, n):
                # same column conflict
                if board[i] == board[j]:
                    conflicts += 1
    
                # diagonal conflict
                if abs(board[i] - board[j]) == abs(i - j):
                    conflicts += 1
    
        return conflicts
    
    
    # Generate best neighbor
    def get_best_neighbor(self, board):
        n = len(board)
        current_conflicts = self.compute_conflicts(board)
    
        best_board = board[:]
        best_conflicts = current_conflicts
    
        # Try moving each queen in its row to every column
        for row in range(n):
            for col in range(n):
                if col == board[row]:
                    continue
    
                new_board = board[:]
                new_board[row] = col
                new_conflicts = self.compute_conflicts(new_board)
    
                if new_conflicts < best_conflicts:
                    best_board = new_board
                    best_conflicts = new_conflicts
    
        return best_board, best_conflicts
    
    
    # Hill Climbing algorithm
    def hill_climb(self, n, max_steps=1000):
        
        # random initial state
        board = [random.randint(0, n - 1) for _ in range(n)]
        current_conflicts = self.compute_conflicts(board)
    
        steps = 0
    
        while current_conflicts != 0 and steps < max_steps:
            neighbor, neighbor_conflicts = self.get_best_neighbor(board)
    
            # if no improvement → stuck
            if neighbor_conflicts >= current_conflicts:
                break
    
            board = neighbor
            current_conflicts = neighbor_conflicts
            steps += 1
    
        return board, current_conflicts
    
    
    # Random Restart wrapper
    def solve_n_queens(self, n, max_restarts=100):
        
        for i in range(max_restarts):
            board, conflicts = self.hill_climb(n)
    
            if conflicts == 0:
                print(f"Solution found after {i+1} restarts!")
                return board
    
        print("No solution found.")
        return None
    
    
    # Display board
    def print_board(self, board):
        
        n = len(board)
        for i in range(n):
            row = ["." for _ in range(n)]
            row[board[i]] = "Q"
            print(" ".join(row))
        print()


# Main program (Entry point to the program)
if __name__ == "__main__":
    N = int(input("Enter value of N: "))
    solver = NQueensHillClimbing()
    start_time = time.time()
    solution = solver.solve_n_queens(N)

    if solution:
        end_time = time.time()
        print("\nFinal Board Configuration:")
        print(solution)
        print(f"\nTime Taken (seconds): {end_time - start_time} seconds")
        
        memory_size = sys.getsizeof(solution)

        for item in solution:
            memory_size += sys.getsizeof(item)

        print(f"\nMemory Size Used (bytes): {memory_size} bytes\n")
        # solver.print_board(solution)
