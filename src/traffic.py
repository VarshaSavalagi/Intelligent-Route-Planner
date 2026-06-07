import random

def apply_traffic(graph):

    for node in graph:

        for edge in graph[node]:

            multiplier = random.uniform(
                1.0,
                1.5
            )

            edge["traffic_time"] = round(
                edge["time"] * multiplier,
                2
            )

    return graph