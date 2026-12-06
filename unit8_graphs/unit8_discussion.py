"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # An empty graph or missing start node has no traversal.
    if start not in graph:
        return []

    # The queue processes nodes in the order they are discovered.
    # This allows BFS to explore nearby nodes before more distant ones.
    queue = deque([start])

    # Mark nodes visited when they enter the queue so shared neighbors
    # and cycles do not cause duplicate visits.
    visited = {start}
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        # Add unvisited neighbors so their connections can be explored.
        # Using get also handles a neighbor with no adjacency-list entry.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores level by level. DFS instead follows a path deeper
    # before returning to explore other paths.
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")

    # Each node is a fictional movie. Each edge represents a
    # recommendation connection, such as a shared genre or audience.
    # Connections appear in both lists because the graph is undirected.
    graph = {
        "Space Voyage": ["Moon Colony", "Robot Mission"],
        "Moon Colony": [
            "Space Voyage",
            "Alien Encounter",
            "Robot Mission"
        ],
        "Robot Mission": [
            "Space Voyage",
            "Moon Colony",
            "Future City"
        ],
        "Alien Encounter": ["Moon Colony", "Deep Space"],
        "Future City": ["Robot Mission", "Deep Space"],
        "Deep Space": ["Alien Encounter", "Future City"]
    }

    for movie, connections in graph.items():
        print(f"{movie}: {', '.join(connections)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    start = "Space Voyage"
    traversal = bfs(graph, start)

    # Direct connections are visited first, followed by connections
    # one additional edge away, and so on.
    print(f"Starting movie: {start}")
    print("Original BFS order:", " -> ".join(traversal))

    # Add a new movie connected to Deep Space. Update both adjacency
    # lists to maintain the undirected connection.
    graph["Ocean Planet"] = ["Deep Space"]
    graph["Deep Space"].append("Ocean Planet")

    print("\nAdded movie: Ocean Planet")
    print("New connection: Deep Space <-> Ocean Planet")
    print("Updated BFS order:", " -> ".join(bfs(graph, start)))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # An empty graph has no starting node, so BFS returns an empty list.
    print("Empty graph:", bfs({}, "Space Voyage"))
    print("Explanation: There are no nodes to visit.")

    # A start node not present in the graph also returns an empty list.
    print("\nMissing start node:", bfs(graph, "Unknown Movie"))
    print("Explanation: The starting movie is not in the graph.")

    # A single isolated node is visited once and has no neighbors.
    single_node_graph = {"Solo Movie": []}
    print("\nSingle-node graph:", bfs(single_node_graph, "Solo Movie"))
    print("Explanation: Only the starting node is visited.")

    # BFS only reaches the component connected to the start node.
    disconnected_graph = {
        "Movie A": ["Movie B"],
        "Movie B": ["Movie A"],
        "Movie C": []
    }
    print("\nDisconnected graph:", bfs(disconnected_graph, "Movie A"))
    print("Explanation: Movie C is disconnected and cannot be reached.")

    # Starting at a different node changes the order of traversal.
    print("\nStarting from Deep Space:", bfs(graph, "Deep Space"))
    print("Explanation: BFS explores connections relative to the new start.")

    # A neighbor without its own graph entry is treated as having no
    # outgoing connections rather than causing a KeyError.
    incomplete_graph = {"Movie A": ["Movie B"]}
    print("\nNeighbor without an entry:", bfs(incomplete_graph, "Movie A"))
    print("Explanation: Movie B is visited but has no listed neighbors.")


if __name__ == "__main__":
    main()