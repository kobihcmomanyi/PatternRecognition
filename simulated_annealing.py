# N-Queens problem using Simulated Annealing algorithm

import random
import math
import time
import sys

class NQueensSimulatedAnnealing:

    def __init__(self, n,
                 initial_temperature=100,
                 cooling_rate=0.95,
                 minimum_temperature=0.001,
                 max_iterations=100000):

        self.n = n
        self.temperature = initial_temperature
        self.cooling_rate = cooling_rate
        self.minimum_temperature = minimum_temperature
        self.max_iterations = max_iterations

    # Generate a random board
    # board[col] = row position of queen
    def random_board(self):
        return [random.randint(0, self.n - 1) for _ in range(self.n)]

    # Calculate number of attacking queen pairs
    def calculate_conflicts(self, board):

        conflicts = 0

        for i in range(self.n):
            for j in range(i + 1, self.n):

                # Same row
                if board[i] == board[j]:
                    conflicts += 1

                # Same diagonal
                elif abs(board[i] - board[j]) == abs(i - j):
                    conflicts += 1

        return conflicts

    # Generate a neighboring state
    # Move one queen to a random row
    def generate_neighbor(self, board):

        neighbor = board.copy()

        # Choose random column
        col = random.randint(0, self.n - 1)

        # Choose different random row
        current_row = neighbor[col]

        new_row = random.randint(0, self.n - 1)

        while new_row == current_row:
            new_row = random.randint(0, self.n - 1)

        neighbor[col] = new_row

        return neighbor

    # Simulated Annealing Algorithm
    def solve(self):

        current_board = self.random_board()
        current_conflicts = self.calculate_conflicts(current_board)

        temperature = self.temperature

        iteration = 0

        print("Initial Board:", current_board)
        print("Initial Conflicts:", current_conflicts)
        print()

        while (temperature > self.minimum_temperature and
               iteration < self.max_iterations):

            # If solution found
            if current_conflicts == 0:
                print("Solution Found!")
                return current_board

            # Generate neighbor
            neighbor = self.generate_neighbor(current_board)
            neighbor_conflicts = self.calculate_conflicts(neighbor)

            # Difference in conflicts
            delta = neighbor_conflicts - current_conflicts

            # Accept better solution
            if delta < 0:

                current_board = neighbor
                current_conflicts = neighbor_conflicts

            # Accept worse solution with probability
            else:
                probability = math.exp(-delta / temperature)

                if random.random() < probability:
                    current_board = neighbor
                    current_conflicts = neighbor_conflicts

            # Cool down temperature
            temperature *= self.cooling_rate

            iteration += 1

            # Print progress every 1000 iterations
            if iteration % 1000 == 0:
                print(f"Iteration: {iteration}")
                print(f"Temperature: {temperature:.5f}")
                print(f"Conflicts: {current_conflicts}")
                print()

        print("Search Ended.")
        return current_board

    # Print chessboard
    def print_board(self, board):

        print("\nFinal Board Configuration:\n")

        for row in range(self.n):

            for col in range(self.n):

                if board[col] == row:
                    print(" Q ", end="")
                else:
                    print(" . ", end="")

            print()

        print()

    # Display solution details
    def display_solution(self, board):

        conflicts = self.calculate_conflicts(board)

        print("Board Representation:")
        print(board)

        print("\nNumber of Conflicts:", conflicts)
        
        self.print_board(board)

# Main program (Entry point to the program)
if __name__ == "__main__":

    n = int(input("Enter value of N: "))

    solver = NQueensSimulatedAnnealing(
        n=n,
        initial_temperature=100,
        cooling_rate=0.95,
        minimum_temperature=0.001,
        max_iterations=100000
    )

    start_time = time.time()
    solution = solver.solve()
    end_time = time.time()

    print(f"\nTime Taken (seconds): {end_time - start_time} seconds")
    memory_size = sys.getsizeof(solution)

    for item in solution:
        memory_size += sys.getsizeof(item)

    print(f"\nMemory Size Used (bytes): {memory_size} bytes\n")
    # solver.display_solution(solution)
