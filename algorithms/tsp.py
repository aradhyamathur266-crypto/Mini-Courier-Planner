from algorithms.dijkstra import dijkstra, reconstruct_path


def nearest_neighbour(graph, warehouse, destinations):
    unvisited = set(destinations)
    unvisited.discard(warehouse)

    current = warehouse
    route = [warehouse]
    detailed_path = [warehouse]
    total_distance = 0

    while unvisited:
        distances, parents = dijkstra(graph, current)

        nearest = min(
            unvisited,
            key=lambda node: (distances[node], node)
        )

        if distances[nearest] == float("inf"):
            raise ValueError("Unreachable delivery location")

        total_distance += distances[nearest]

        path = reconstruct_path(parents, nearest)
        detailed_path.extend(path[1:])

        route.append(nearest)
        unvisited.remove(nearest)

        current = nearest

    # Return to warehouse
    distances, parents = dijkstra(graph, current)

    total_distance += distances[warehouse]

    path = reconstruct_path(parents, warehouse)
    detailed_path.extend(path[1:])

    route.append(warehouse)

    return route, total_distance, detailed_path