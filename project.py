import sys
from collections import deque
import heapq


graph = {
    "Catarman Municipal Hall": [
        ("Catarman Public Market", 0.4),
        ("Catarman Cathedral", 0.5)
    ],
    "Catarman Public Market": [
        ("Catarman Municipal Hall", 0.4),
        ("Catarman Bus Terminal", 0.9),
        ("Rural Health Unit (RHU)", 0.7)
    ],
    "Catarman Cathedral": [
        ("Catarman Municipal Hall", 0.5),
        ("Jose P. Rizal Park", 0.3),
        ("Catarman Police Station", 0.6)
    ],
    "Catarman Bus Terminal": [
        ("Catarman Public Market", 0.9),
        ("Dalakit Barangay Hall", 1.2)
    ],
    "Jose P. Rizal Park": [
        ("Catarman Cathedral", 0.3),
        ("UEP Main Gate", 1.5)
    ],
    "Dalakit Barangay Hall": [
        ("Catarman Bus Terminal", 1.2),
        ("Northern Samar Provincial Hospital", 1.0)
    ],
    "Catarman Police Station": [
        ("Catarman Cathedral", 0.6),
        ("Catarman Central Elementary School", 0.5)
    ],
    "Rural Health Unit (RHU)": [
        ("Catarman Public Market", 0.7),
        ("Northern Samar Provincial Hospital", 0.8)
    ],
    "UEP Main Gate": [
        ("Jose P. Rizal Park", 1.5),
        ("UEP Admin Building", 0.6)
    ],
    "Northern Samar Provincial Hospital": [
        ("Dalakit Barangay Hall", 1.0),
        ("Rural Health Unit (RHU)", 0.8)
    ],
    "Catarman Central Elementary School": [
        ("Catarman Police Station", 0.5),
        ("Northern Samar National High School", 0.7)
    ],
    "UEP Admin Building": [
        ("UEP Main Gate", 0.6)
    ],
    "Northern Samar National High School": [
        ("Catarman Central Elementary School", 0.7),
        ("Catarman Airport", 2.5)
    ],
    "Catarman Airport": [
        ("Northern Samar National High School", 2.5),
        ("Catarman Port", 3.0)
    ],
    "Catarman Port": [
        ("Catarman Airport", 3.0)
    ],
    "Biri Island Ferry Dock (Disconnected)": []
}


def bfs(graph, start, goal):
    """
    Breadth-First Search (Unweighted).
    Finds a route with the fewest edges.
    Returns: (path_list, total_distance, edges_count) or (None, None, None)
    """
    if start not in graph or goal not in graph:
        return None, None, None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path, calculate_distance(graph, path), len(path) - 1

        for neighbor, _ in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None, None, None


def dfs(graph, start, goal):
    """
    Depth-First Search (Unweighted).
    Finds a valid route using recursion, does not guarantee shortest path.
    Returns: (path_list, total_distance, edges_count) or (None, None, None)
    """
    if start not in graph or goal not in graph:
        return None, None, None

    visited = set()

    def _dfs_recursive(current, path):
        if current == goal:
            return path
        visited.add(current)
        for neighbor, _ in graph[current]:
            if neighbor not in visited:
                result = _dfs_recursive(neighbor, path + [neighbor])
                if result is not None:
                    return result
        return None

    path = _dfs_recursive(start, [start])
    if path:
        return path, calculate_distance(graph, path), len(path) - 1
    return None, None, None


def dijkstra(graph, start, goal):
    """
    Dijkstra's Algorithm (Weighted).
    Finds the route with the minimum total distance (km).
    Returns: (path_list, total_distance, edges_count) or (None, None, None)
    """
    if start not in graph or goal not in graph:
        return None, None, None

    pq = [(0.0, start, [start])]
    visited = set()

    while pq:
        dist, current, path = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return path, round(dist, 2), len(path) - 1

        for neighbor, weight in graph[current]:
            if neighbor not in visited:
                new_dist = dist + weight
                heapq.heappush(pq, (new_dist, neighbor, path + [neighbor]))

    return None, None, None


def calculate_distance(graph, path):
    """Helper to sum edge weights along a found path."""
    total = 0.0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        for neighbor, weight in graph[u]:
            if neighbor == v:
                total += weight
                break
    return round(total, 2)



def display_locations():
    print("\nAvailable locations:")
    locations = list(graph.keys())
    for idx, loc in enumerate(locations, 1):
        print(f"  {idx:2d}. {loc}")
    print("-" * 60)


def resolve_location(user_input, locations):
    """
    Accepts either exact location name (case-insensitive) or its list number.
    Returns canonical location name, or None if invalid.
    """
    cleaned = user_input.strip()
    if not cleaned:
        return None

    if cleaned.isdigit():
        index = int(cleaned) - 1
        if 0 <= index < len(locations):
            return locations[index]
        return None

    lookup = {loc.lower(): loc for loc in locations}
    return lookup.get(cleaned.lower())


def print_route(path, distance, edges):
    print("\nRoute found:")
    print(" -> ".join(path))
    print(f"Total locations visited: {edges + 1} ({edges} edges)")
    print(f"Total distance: {distance} km")




def main():
    locations = list(graph.keys())

    while True:
        print("\n" + "=" * 60)
        print("  CATARMAN, NORTHERN SAMAR PATHFINDING CONSOLE APP")
        print("=" * 60)
        display_locations()


        start_input = input("\nStarting point (name or number): ").strip()
        start = resolve_location(start_input, locations)
        if not start:
            print(f"Error: '{start_input}' is an unknown location. Please try again.")
            continue


        goal_input = input("Destination (name or number): ").strip()
        goal = resolve_location(goal_input, locations)
        if not goal:
            print(f"Error: '{goal_input}' is an unknown location. Please try again.")
            continue


        print("\nChoose an algorithm:")
        print("  1. BFS (fewest edges)")
        print("  2. DFS (any valid route)")
        print("  3. Dijkstra (shortest distance)")
        choice = input("> ").strip()

        if choice == "1":
            algo_name = "BFS"
            path, dist, edges = bfs(graph, start, goal)
        elif choice == "2":
            algo_name = "DFS"
            path, dist, edges = dfs(graph, start, goal)
        elif choice == "3":
            algo_name = "Dijkstra"
            path, dist, edges = dijkstra(graph, start, goal)
        else:
            print("Error: Invalid algorithm choice. Please enter 1, 2, or 3.")
            continue


        print(f"\n--- {algo_name} Result ---")
        if path:
            print_route(path, dist, edges)
        else:
            print(f"No route exists between '{start}' and '{goal}'.")


        again = input("\nRun another search? (y/n): ").strip().lower()
        if again != "y":
            print("Exiting application. Goodbye!")
            break


if __name__ == "__main__":
    main()