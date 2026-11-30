import heapq


def build_graph(roads):
    graph = {}

    for u, v, distance in roads:
        graph.setdefault(u, []).append((v, distance))
        graph.setdefault(v, []).append((u, distance))

    return graph


def dijkstra(graph, source):
    distances = {
        node: float("inf") for node in graph
    }

    parents = {
        node: None for node in graph
    }

    distances[source] = 0
    queue = [(0, source)]

    while queue:
        current_distance, current_node = heapq.heappop(queue)

        if current_distance > distances[current_node]:
            continue

        for neighbour, weight in graph[current_node]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                parents[neighbour] = current_node

                heapq.heappush(
                    queue, (new_distance, neighbour)
                )

    return distances, parents


def reconstruct_path(parents, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = parents[current]

    return path[::-1]