import time
import random
from typing import List, Set

REFERENCE_VALUES = {
    "brock200_1.clq": {"clique_10": 20, "clique_6": 17, "points_per_vertex": 1.33},
    "brock200_2.clq": {"clique_10": 10, "clique_6": 8, "points_per_vertex": 2.00},
    "brock200_3.clq": {"clique_10": 14, "clique_6": 11, "points_per_vertex": 1.33},
    "brock200_4.clq": {"clique_10": 16, "clique_6": 13, "points_per_vertex": 1.33},
    "brock400_1.clq": {"clique_10": 24, "clique_6": 20, "points_per_vertex": 1.00},
    "brock400_2.clq": {"clique_10": 25, "clique_6": 21, "points_per_vertex": 1.00},
    "brock400_3.clq": {"clique_10": 24, "clique_6": 21, "points_per_vertex": 1.33},
    "brock400_4.clq": {"clique_10": 24, "clique_6": 20, "points_per_vertex": 1.00},
    "C125.9.clq": {"clique_10": 34, "clique_6": 31, "points_per_vertex": 1.33},
    "gen200_p0.9_44.clq": {"clique_10": 40, "clique_6": 33, "points_per_vertex": 0.57},
    "gen200_p0.9_55.clq": {"clique_10": 48, "clique_6": 38, "points_per_vertex": 0.40},
    "hamming8-4.clq": {"clique_10": 16, "clique_6": 16, "points_per_vertex": 0.38},
    "johnson16-2-4.clq": {"clique_10": 8, "clique_6": 8, "points_per_vertex": 0.75},
    "johnson8-2-4.clq": {"clique_10": 4, "clique_6": 4, "points_per_vertex": 1.50},
    "keller4.clq": {"clique_10": 11, "clique_6": 9, "points_per_vertex": 2.00},
    "MANN_a27.clq": {"clique_10": 126, "clique_6": 123, "points_per_vertex": 1.33},
    "MANN_a9.clq": {"clique_10": 16, "clique_6": 16, "points_per_vertex": 0.38},
    "p_hat1000-1.clq": {"clique_10": 10, "clique_6": 8, "points_per_vertex": 2.00},
    "p_hat1000-2.clq": {"clique_10": 46, "clique_6": 42, "points_per_vertex": 1.00},
    "p_hat1500-1.clq": {"clique_10": 11, "clique_6": 9, "points_per_vertex": 2.00},
    "p_hat300-3.clq": {"clique_10": 34, "clique_6": 32, "points_per_vertex": 2.00},
    "p_hat500-3.clq": {"clique_10": 49, "clique_6": 44, "points_per_vertex": 0.80},
    "san1000.clq": {"clique_10": 10, "clique_6": 8, "points_per_vertex": 2.00},
    "sanr200_0.9.clq": {"clique_10": 41, "clique_6": 37, "points_per_vertex": 1.00},
    "sanr400_0.7.clq": {"clique_10": 21, "clique_6": 17, "points_per_vertex": 1.00}
}


def calculate_score(my_clique_size, ref_clique_10, ref_clique_6, points_per_vertex):
    if ref_clique_10 == ref_clique_6 and my_clique_size == ref_clique_10:
        return 10.0
    return max(6 + (my_clique_size - ref_clique_6) * points_per_vertex, 0.0)


class MaxCliqueProblem:
    def __init__(self):
        self.neighbour_sets: List[Set[int]] = []
        self.best_clique: List[int] = []

    def read_graph_file(self, filename: str):
        with open(filename, "r") as f:
            for line in f:
                if line.startswith("c"):
                    continue
                parts = line.split()
                if not parts:
                    continue
                if parts[0] == "p":
                    _, _, n, _ = parts
                    self.neighbour_sets = [set() for _ in range(int(n))]
                else:
                    _, a, b = parts
                    a = int(a) - 1
                    b = int(b) - 1
                    self.neighbour_sets[a].add(b)
                    self.neighbour_sets[b].add(a)

    def find_clique(self, randomization=10, iterations=1000):
        neigh = self.neighbour_sets
        n = len(neigh)
        best_clique = []

        for it in range(iterations):
            clique = []
            candidates = set(range(n))

            while candidates:
                candidates_list = sorted(
                    candidates,
                    key=lambda v: len(neigh[v] & candidates),
                    reverse=True
                )

                k = max(1, randomization - it * randomization // iterations)
                v = random.choice(candidates_list[:k])

                clique.append(v)
                candidates &= neigh[v]

            if len(clique) > len(best_clique):
                best_clique = clique

        self.best_clique = best_clique

    def get_clique(self):
        return self.best_clique

    def check(self) -> bool:
        neigh = self.neighbour_sets
        clique = self.best_clique
        for i in clique:
            ni = neigh[i]
            for j in clique:
                if i != j and j not in ni:
                    return False
        return True


if __name__ == "__main__":
    iterations = int(input("Number of iterations: "))
    randomization = int(input("Randomization (top-k candidates): "))
    # iterations=200
    # randomization=5

    files = [
        "brock200_1.clq", "brock200_2.clq", "brock200_3.clq", "brock200_4.clq",
        "brock400_1.clq", "brock400_2.clq", "brock400_3.clq", "brock400_4.clq",
        "C125.9.clq", "gen200_p0.9_44.clq", "gen200_p0.9_55.clq", "hamming8-4.clq",
        "johnson16-2-4.clq", "johnson8-2-4.clq", "keller4.clq",
        "MANN_a27.clq", "MANN_a9.clq",
        "p_hat1000-1.clq", "p_hat1000-2.clq", "p_hat1500-1.clq",
        "p_hat300-3.clq", "p_hat500-3.clq",
        "san1000.clq", "sanr200_0.9.clq", "sanr400_0.7.clq"
    ]

    results = []

    with open("clique_optimized.csv", "w") as fout:
        fout.write("File; Clique; Time (sec); Score\n")

        for file in files:
            problem = MaxCliqueProblem()
            problem.read_graph_file(file)

            start = time.time()
            problem.find_clique(randomization, iterations)
            elapsed = time.time() - start

            size = len(problem.get_clique())
            score = 0.0
            if file in REFERENCE_VALUES:
                ref = REFERENCE_VALUES[file]
                score = calculate_score(size, ref["clique_10"], ref["clique_6"], ref["points_per_vertex"])

            results.append(score)

            print(f"{file}, result = {size}, time = {elapsed:.3f} sec, score = {score:.2f}")
            fout.write(f"{file}; {size}; {elapsed:.3f}; {score:.2f}\n")

    if results:
        avg_score = sum(results) / len(results)
        print("-" * 60)
        print(f"Average Score: {avg_score:.2f}")
