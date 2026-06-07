import pandas as pd

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, distance, time):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(
            {
                "node": v,
                "distance": distance,
                "time": time
            }
        )

        self.graph[v].append(
            {
                "node": u,
                "distance": distance,
                "time": time
            }
        )

    def load_csv(self, file_path):

        df = pd.read_csv(file_path)

        for _, row in df.iterrows():

            self.add_edge(
                row["source"],
                row["destination"],
                row["distance"],
                row["time"]
            )

    def display(self):

        print("\nGRAPH STRUCTURE\n")

        for node, neighbors in self.graph.items():
            print(node, "->", neighbors)