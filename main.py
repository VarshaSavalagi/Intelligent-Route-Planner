from src.graph import Graph
from src.algorithms import bfs
from src.algorithms import dfs
from src.algorithms import dijkstra
from src.algorithms import astar

from src.traffic import apply_traffic
from src.routes import generate_alternative_routes
from src.visualization import visualize
from src.utils import save_report

def main():

    print("\nINTELLIGENT ROUTE PLANNER")
    print("="*60)

    graph_obj = Graph()

    graph_obj.load_csv(
        "data/roads.csv"
    )

    graph_obj.display()

    graph = graph_obj.graph

    apply_traffic(graph)

    source = "A"
    destination = "F"

    bfs_result = bfs(
        graph,
        source
    )

    dfs_result = dfs(
        graph,
        source
    )

    distance, path = dijkstra(
        graph,
        source,
        destination,
        metric="distance"
    )

    time_cost, astar_path = astar(
        graph,
        source,
        destination
    )

    alternatives = generate_alternative_routes(
        graph
    )

    print("\nBFS")
    print(bfs_result)

    print("\nDFS")
    print(dfs_result)

    print("\nDIJKSTRA ROUTE")
    print(path)

    print(
        "\nDISTANCE:",
        distance
    )

    print("\nA* ROUTE")
    print(astar_path)

    print(
        "\nTIME:",
        time_cost
    )

    save_report(
        bfs_result,
        dfs_result,
        distance,
        path,
        alternatives
    )

    visualize(
        graph,
        path
    )

    print(
        "\nReport Generated:"
    )
    print(
        "outputs/route_report.txt"
    )

    print(
        "\nImage Generated:"
    )
    print(
        "images/route_visualization.png"
    )

if __name__ == "__main__":
    main()