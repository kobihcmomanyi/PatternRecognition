# N-Queens problem using Genetic Algorithm

import random
import time
import sys

class GeneticNQueens:

    def __init__(
        self,
        n=8,
        population_size=100,
        mutation_rate=0.1,
        generations=1000
    ):
        self.n = n
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.generations = generations
        self.solution = []

    # Create a chromosome
    # Example for N = 4:
    # [1, 3, 0, 2]
    def create_chromosome(self):
        chromosome = list(range(self.n))
        random.shuffle(chromosome)
        return chromosome

    # Create initial population
    def create_population(self):
        return [
            self.create_chromosome()
            for _ in range(self.population_size)
        ]

    # Calculate fitness
    #
    # Maximum fitness:
    # n * (n - 1) / 2
    #
    # Fitness = max_pairs - conflicts
    def fitness(self, chromosome):

        conflicts = 0

        for i in range(self.n):
            for j in range(i + 1, self.n):

                # diagonal conflict
                if abs(i - j) == abs(chromosome[i] - chromosome[j]):
                    conflicts += 1

        max_pairs = (self.n * (self.n - 1)) // 2

        return max_pairs - conflicts

    # Selection using Tournament Selection
    def selection(self, population):

        tournament_size = 5

        tournament = random.sample(population, tournament_size)

        tournament = sorted(
            tournament,
            key=lambda x: self.fitness(x),
            reverse=True
        )

        return tournament[0]

    # Ordered Crossover
    def crossover(self, parent1, parent2):

        start = random.randint(0, self.n - 2)
        end = random.randint(start + 1, self.n - 1)

        child = [-1] * self.n

        # Copy segment from parent1
        child[start:end + 1] = parent1[start:end + 1]

        # Fill remaining positions from parent2
        pointer = 0

        for gene in parent2:

            if gene not in child:

                while child[pointer] != -1:
                    pointer += 1

                child[pointer] = gene

        return child

    # Mutation
    # Swap two positions
    def mutate(self, chromosome):

        chromosome = chromosome[:]

        if random.random() < self.mutation_rate:

            i = random.randint(0, self.n - 1)
            j = random.randint(0, self.n - 1)

            chromosome[i], chromosome[j] = (
                chromosome[j],
                chromosome[i]
            )

        return chromosome

    # Print chessboard
    def print_board(self, chromosome):

        print("\nSolution Board:\n")

        for row in range(self.n):

            line = ""

            for col in range(self.n):

                if chromosome[row] == col:
                    line += " Q "
                else:
                    line += " . "

            print(line)

    # Main genetic algorithm
    def solve(self):

        population = self.create_population()

        max_fitness = (self.n * (self.n - 1)) // 2

        for generation in range(self.generations):

            # Sort population by fitness
            population = sorted(
                population,
                key=lambda x: self.fitness(x),
                reverse=True
            )

            best = population[0]
            best_fitness = self.fitness(best)

            #print(
            #    f"Generation {generation} | "
            #    f"Best Fitness = {best_fitness}"
            #)

            # Solution found
            if best_fitness == max_fitness:

                print("\nSolution Found!")
                print("Chromosome:", best)

                self.solution = best
                # self.print_board(best)

                return best

            new_population = []

            # Elitism
            new_population.append(best)

            # Generate offspring
            while len(new_population) < self.population_size:

                parent1 = self.selection(population)
                parent2 = self.selection(population)

                child = self.crossover(parent1, parent2)

                child = self.mutate(child)

                new_population.append(child)

            population = new_population

        print("\nNo solution found.")
        return None


# Main program (Entry point to the program)
if __name__ == "__main__":

    n = int(input("Enter value of N: "))

    ga = GeneticNQueens(
        n=n,
        population_size=100,
        mutation_rate=0.1,
        generations=1000
    )

    start_time = time.time()
    ga.solve()
    end_time = time.time()

    print(f"\nTime Taken (seconds): {end_time - start_time} seconds")
    memory_size = sys.getsizeof(ga.solution)

    for item in ga.solution:
        memory_size += sys.getsizeof(item)

    print(f"\nMemory Size Used (bytes): {memory_size} bytes\n")
