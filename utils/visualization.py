import math
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path


def visualize_route(roads, warehouse, selected,
                    detailed_path, total_distance):

    graph = nx.Graph()

    for u, v, distance in roads:
        graph.add_edge(u, v, weight=distance)

    destinations = {
        p["destination"] for p in selected
    }

    # Circular layout without NumPy random module
    nodes = list(graph.nodes())

    pos = {
        node: (
            math.cos(2 * math.pi * i / len(nodes)),
            math.sin(2 * math.pi * i / len(nodes))
        )
        for i, node in enumerate(nodes)
    }

    # Assign colors to locations
    colors = []

    for node in graph.nodes():
        if node == warehouse:
            colors.append("#F59E0B")
        elif node in destinations:
            colors.append("#22C55E")
        else:
            colors.append("#CBD5E1")

    plt.figure(figsize=(12, 8))

    # Draw all roads
    nx.draw_networkx_edges(
        graph, pos,
        edge_color="#94A3B8",
        width=1.5
    )

    # Highlight the selected delivery route
    route_edges = list(zip(
        detailed_path[:-1],
        detailed_path[1:]
    ))

    nx.draw_networkx_edges(
        graph, pos,
        edgelist=route_edges,
        edge_color="#2563EB",
        width=3
    )

    # Draw locations
    nx.draw_networkx_nodes(
        graph, pos,
        node_color=colors,
        node_size=2200,
        edgecolors="#334155"
    )

    # Display location names
    nx.draw_networkx_labels(
        graph, pos,
        font_size=10,
        font_weight="bold"
    )

    # Display road distances
    edge_labels = nx.get_edge_attributes(
        graph, "weight"
    )

    nx.draw_networkx_edge_labels(
        graph, pos,
        edge_labels=edge_labels,
        font_size=10
    )

    # Graph title
    plt.title(
        f"Mini-Courier Planner\n"
        f"Delivery Route | Total Distance: {total_distance} km",
        fontsize=16,
        fontweight="bold"
    )

    # Legend
    plt.plot([], [], "o", color="#F59E0B",
             label="Warehouse")

    plt.plot([], [], "o", color="#22C55E",
             label="Selected Delivery Location")

    plt.plot([], [], "o", color="#CBD5E1",
             label="Other Location")

    plt.plot([], [], color="#2563EB",
             linewidth=3, label="Delivery Route")

    plt.legend(loc="upper left")
    plt.axis("off")
    plt.tight_layout()

    # Save visualization
    results = Path(__file__).resolve().parent.parent / "results"
    results.mkdir(exist_ok=True)

    plt.savefig(
        results / "delivery_route.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nDelivery route visualization saved!")