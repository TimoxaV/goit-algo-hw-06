import heapq
import networkx as nx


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


def find_shortest_distances(graph, start):
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, attributes in graph[current_vertex].items():
            weight = attributes["weight"]
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


start_node = "Center"
shortest_paths = find_shortest_distances(bus_stops_graph, start_node)

print(f"Shortest distances from start node - '{start_node}':")
for node, dist in shortest_paths.items():
    print(f"{node}: {dist}")

