from src.algorithms import dijkstra

def generate_alternative_routes(graph):

    routes = []

    try:

        routes.append(
            dijkstra(
                graph,
                "A",
                "F",
                "distance"
            )
        )

        routes.append(
            dijkstra(
                graph,
                "A",
                "F",
                "time"
            )
        )

    except:
        pass

    return routes