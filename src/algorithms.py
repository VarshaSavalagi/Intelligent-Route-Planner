from collections import deque
import heapq

def bfs(graph, start):

    visited = set()
    queue = deque([start])

    result = []

    while queue:

        node = queue.popleft()

        if node not in visited:

            visited.add(node)
            result.append(node)

            for neighbor in graph[node]:

                if neighbor["node"] not in visited:
                    queue.append(neighbor["node"])

    return result


def dfs(graph, start):

    visited = set()
    stack = [start]

    result = []

    while stack:

        node = stack.pop()

        if node not in visited:

            visited.add(node)
            result.append(node)

            for neighbor in reversed(graph[node]):
                stack.append(neighbor["node"])

    return result


def dijkstra(graph, start, end, metric="distance"):

    pq = [(0, start)]

    distances = {
        node: float("inf")
        for node in graph
    }

    distances[start] = 0

    parent = {
        start: None
    }

    while pq:

        current_cost, current_node = heapq.heappop(pq)

        if current_node == end:
            break

        for neighbor in graph[current_node]:

            weight = neighbor[metric]

            new_cost = current_cost + weight

            if new_cost < distances[neighbor["node"]]:

                distances[neighbor["node"]] = new_cost

                parent[neighbor["node"]] = current_node

                heapq.heappush(
                    pq,
                    (
                        new_cost,
                        neighbor["node"]
                    )
                )

    path = []

    node = end

    while node is not None:
        path.append(node)
        node = parent.get(node)

    path.reverse()

    return distances[end], path


def astar(graph, start, end):

    return dijkstra(
        graph,
        start,
        end,
        metric="time"
    )