"""Breadth-First Search and Depth-First Search on an undirected graph."""
from collections import deque


def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def dfs(graph, vertex, visited=None):
    if visited is None:
        visited = set()
    visited.add(vertex)
    order = [vertex]
    for neighbour in graph[vertex]:
        if neighbour not in visited:
            order += dfs(graph, neighbour, visited)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("BFS:", " -> ".join(bfs(graph, "A")))
    print("DFS:", " -> ".join(dfs(graph, "A")))
