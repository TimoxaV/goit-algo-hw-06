import networkx as nx
import matplotlib.pyplot as plt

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
    ("Center", "Hospital", 5)
]

bus_stops_graph.add_weighted_edges_from(edges)

pos = nx.spring_layout(bus_stops_graph, seed=50)
edge_labels = nx.get_edge_attributes(bus_stops_graph, "weight")

plt.figure(figsize=(8, 6))
nx.draw(bus_stops_graph, pos, with_labels=True, node_size=2000, node_color="yellow")
nx.draw_networkx_edge_labels(bus_stops_graph, pos, edge_labels=edge_labels)
plt.title("Bus stops")
plt.show()
