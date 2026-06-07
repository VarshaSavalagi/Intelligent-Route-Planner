import os
import networkx as nx
import matplotlib.pyplot as plt

def visualize(graph, shortest_path):

    G = nx.Graph()

    for node in graph:

        for neighbor in graph[node]:

            G.add_edge(
                node,
                neighbor["node"],
                weight=neighbor["distance"]
            )

    pos = nx.spring_layout(
        G,
        seed=42
    )

    plt.figure(
        figsize=(10,7)
    )

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_size=2000
    )

    labels = nx.get_edge_attributes(
        G,
        "weight"
    )

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=labels
    )

    edges = list(
        zip(
            shortest_path,
            shortest_path[1:]
        )
    )

    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=edges,
        width=4
    )

    os.makedirs(
        "images",
        exist_ok=True
    )

    plt.savefig(
    "images/route_visualization.png",
    bbox_inches="tight",
    dpi=300
)

    plt.close()