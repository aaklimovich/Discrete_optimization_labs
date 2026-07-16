import time
import random
from typing import List, Set

class ColoringProblem:
    def __init__(self):
        self.colors: List[int] = []
        self.maxcolor: int = 0
        self.neighbour_sets: List[Set[int]] = []

    def read_graph_file(self, filename: str):
        with open(filename, "r") as f:
            for line in f:
                if line.startswith("c"):
                    continue
                if line.startswith("p"):
                    _, _, vertices, edges = line.split()
                    vertices = int(vertices)
                    self.neighbour_sets = [set() for _ in range(vertices)]
                    self.colors = [0] * vertices
                else:
                    parts = line.split()
                    if len(parts) == 3:
                        _, u, v = parts
                        u, v = int(u) - 1, int(v) - 1
                        self.neighbour_sets[u].add(v)
                        self.neighbour_sets[v].add(u)

    def graph_coloring(self):
        n = len(self.neighbour_sets)
        self.colors = [0] * n
        self.maxcolor = 0

        degrees = [len(nei) for nei in self.neighbour_sets]

        sat = [0] * n

        uncolored = set(range(n))

        while uncolored:
            v = max(uncolored, key=lambda x: (sat[x], degrees[x]))

            neighbor_colors = {self.colors[u] for u in self.neighbour_sets[v]}
            c = 1
            while c in neighbor_colors:
                c += 1

            self.colors[v] = c
            self.maxcolor = max(self.maxcolor, c)
            uncolored.remove(v)

            for u in self.neighbour_sets[v]:
                if self.colors[u] == 0:
                    seen = {self.colors[w] for w in self.neighbour_sets[u] if self.colors[w] != 0}
                    sat[u] = len(seen)

    def check(self):
        for i in range(len(self.neighbour_sets)):
            if self.colors[i] == 0:
                print(f"Vertex {i + 1} is not colored")
                return False
            for n in self.neighbour_sets[i]:
                if self.colors[i] == self.colors[n]:
                    print(f"Neighbour vertices {i + 1}, {n + 1} have the same color")
                    return False
        return True

    def get_number_of_colors(self):
        return self.maxcolor

    def get_colors(self):
        return self.colors


if __name__ == "__main__":
    files = [
        "myciel3.col", "myciel7.col", "school1.col", "school1_nsh.col",
        "anna.col", "miles1000.col", "miles1500.col", "le450_5a.col", "le450_15b.col", "queen11_11.col"
    ]

    with open("color.csv", "w") as fout:
        fout.write("Instance; Colors; Time (sec)\n")
        print("Instance; Colors; Time (sec)")

        for file in files:
            problem = ColoringProblem()
            problem.read_graph_file(file)

            start = time.time()
            problem.graph_coloring()
            t = time.time() - start

            if not problem.check():
                print("*** WARNING: incorrect coloring ***")
                fout.write("*** WARNING: incorrect coloring ***\n")

            fout.write(f"{file}; {problem.get_number_of_colors()}; {t:.6f}\n")
            print(f"{file}; {problem.get_number_of_colors()}; {t:.6f}")
