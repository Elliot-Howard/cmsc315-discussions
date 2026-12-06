# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## Implementation

I created an undirected graph using a Python adjacency list. Each node
represented a fictional movie, and each edge represented a recommendation
connection, such as a shared genre or audience.

I implemented breadth-first search (BFS) using a queue from
`collections.deque`. The queue processed movies in the order they were
discovered, so BFS visited nearby connections before moving to movies
farther away. I used a set to track visited nodes and prevent repeated
visits when the graph contained cycles or shared connections.

I started the traversal at `Space Voyage`, then added `Ocean Planet`
and connected it to `Deep Space`. I ran BFS again to show how adding a
node changed the traversal.

## Edge Cases

I tested the following cases:

- **Empty graph:** BFS returned an empty list because there were no nodes
  to visit.
- **Missing start node:** BFS returned an empty list because the starting
  movie was not in the graph.
- **Single-node graph:** BFS visited the starting node once.
- **Disconnected graph:** BFS visited only nodes reachable from the
  starting node.
- **Different start node:** BFS produced an order based on the new
  starting node's connections.
- **Neighbor without an adjacency-list entry:** BFS visited the neighbor
  and treated it as having no outgoing connections.

## BFS Analysis and Real-World Use

In the movie recommendation example, BFS explored content connected
directly to the starting movie before exploring more distant connections.
This approach could help a streaming platform find related content close
to a user's interests. The traversal itself did not rank movies by
popularity; a recommendation system would need additional information,
such as viewing or rating data, to do that.

BFS had a time complexity of O(V + E), where V represented the number of
vertices and E represented the number of edges examined. It required
O(V) additional space for the queue, visited set, and traversal order.

Unlike BFS, depth-first search (DFS) followed a path as deeply as possible
before returning to explore other paths. BFS was useful for finding the
fewest-edge path in an unweighted graph, while DFS could be useful for
exploring deeper recommendation paths.