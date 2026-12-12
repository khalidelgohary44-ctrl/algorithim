import heapq


def dijkstra(adj_list, start):
    distances = {node: float("inf") for node in adj_list}
    previous = {node: None for node in adj_list}

    if start not in distances:
        return distances, previous

    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > distances[u]:
            continue

        for v, weight in adj_list.get(u, []):
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights (>= 0).")

            new_dist = current_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                previous[v] = u
                heapq.heappush(pq, (new_dist, v))

    return distances, previous


def reconstruct_path(previous, start, target):
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        if curr == start:
            break
        curr = previous.get(curr)

    path.reverse()
    if not path or path[0] != start:
        return []
    return path


if __name__ == "__main__":
    campus_map = {
        "Gate": [("Library", 4), ("Engineering", 2)],
        "Library": [("Gate", 4), ("Engineering", 1), ("Cafeteria", 5)],
        "Engineering": [("Gate", 2), ("Library", 1), ("CS_Dept", 8), ("Cafeteria", 10)],
        "CS_Dept": [("Engineering", 8), ("Dorm", 2)],
        "Cafeteria": [("Library", 5), ("Engineering", 10), ("Dorm", 3)],
        "Dorm": [("CS_Dept", 2), ("Cafeteria", 3)],
    }

    start_building = "Gate"
    target_building = "Dorm"

    distances, previous = dijkstra(campus_map, start_building)
    shortest_path = reconstruct_path(previous, start_building, target_building)

    print(f"=== Shortest Path ({start_building} -> {target_building}) ===")
    if shortest_path:
        print("Path:", " -> ".join(shortest_path))
        print("Total cost/time:", distances[target_building])
    else:
        print("No path found.")

    print(f"\n=== All Shortest Distances from {start_building} ===")
    for node, dist in distances.items():
        print(f"  {start_building} -> {node} : {dist}")