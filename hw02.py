import networkx as nx
from collections import deque


bus_stops_graph = nx.Graph()
stops = ["Center", "Stadium", "University", "Park", "Square One", "Hospital"]
bus_stops_graph.add_nodes_from(stops)

edges = [
    ("Center", "Stadium", 5),
    ("Center", "University", 5),
    ("Center", "Park", 4),
    ("Park", "Square One", 6),
    ("Square One", "Hospital", 6),
    ("University", "Hospital", 4),
    ("Stadium", "Square One", 8),
    ("Center", "Hospital", 5),
]

bus_stops_graph.add_weighted_edges_from(edges)


def find_bfs_path(graph, start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph.neighbors(node):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

    return None


def find_dfs_path(graph, start, goal):
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph.neighbors(node):
                new_path = list(path)
                new_path.append(neighbor)
                stack.append(new_path)

    return None


start = "University"
end = "Stadium"

print("BFS path:", find_bfs_path(bus_stops_graph, start, end))
print("DFS path:", find_dfs_path(bus_stops_graph, start, end))
