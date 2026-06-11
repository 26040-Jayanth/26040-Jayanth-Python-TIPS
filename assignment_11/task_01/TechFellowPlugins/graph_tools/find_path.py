"""."""  # noqa: INP001

import heapq
from collections import deque


def is_graph_connected(graph: dict) -> bool:
    """Checks if the graph is directed.

    Args:
        graph (dict {node: [neighbors]}): Holds the value of graph

    """
    if not graph:
        return True

    visited = set()
    start = next(iter(graph))

    def dfs(node: str) -> None:
        visited.add(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start)
    return len(visited) == len(graph)


def find_shortest_path(graph: dict, start: int, end: int) -> list[int]:
    """Computes the shortest path from source to destination.

    Unweighted shortest path using BFS
    Args:
        graph: (dict {node: [neighbors]})
        start (int): Holds the starting node
        end (int): Holds teh destination node
    Returns:
        list[int]

    """
    if start not in graph or end not in graph:
        return None

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        node, path = queue.popleft()

        if node == end:
            return path

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, [*path, neighbor]))

    return None


def find_shortest_path_weighted(graph: dict,
                                start: int, end: int) -> (heapq, float):
    """Computes the shortest path to destination.

    This function returns the shortest path to the destination in a weighted
    graph using Dijkstra algorithm.

    Args:
        graph (dict {node: [(neighbor, weight)]}): Holds the graph data
        start (int): Holds the start position
        end (int): Holds the end destination
    """
    heap = [(0, start, [start])]
    visited = {}

    while heap:
        cost, node, path = heapq.heappop(heap)

        if node in visited and visited[node] <= cost:
            continue

        visited[node] = cost

        if node == end:
            return path, cost

        for neighbor, weight in graph.get(node, []):
            heapq.heappush(heap, (cost + weight, neighbor, [*path, neighbor]))

    return None, float("inf")
