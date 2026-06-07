import os

def save_report(
        bfs_result,
        dfs_result,
        distance,
        path,
        alternatives
):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    with open(
        "outputs/route_report.txt",
        "w"
    ) as file:

        file.write(
            "INTELLIGENT ROUTE PLANNER REPORT\n"
        )

        file.write(
            "="*50 + "\n\n"
        )

        file.write(
            f"BFS : {bfs_result}\n\n"
        )

        file.write(
            f"DFS : {dfs_result}\n\n"
        )

        file.write(
            f"Shortest Path : {' -> '.join(path)}\n\n"
        )

        file.write(
            f"Distance : {distance}\n\n"
        )

        file.write(
            "Alternative Routes\n"
        )

        for route in alternatives:

            file.write(
                str(route) + "\n"
            )