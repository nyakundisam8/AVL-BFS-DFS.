# DSA: AVL Tree, BFS and DFS

- `avl_tree.py`: AVL insertion with imbalance detection and rotations
- `bfs_dfs.py`: Breadth-First and Depth-First Search

Run with `python3 avl_tree.py` or `python3 bfs_dfs.py`.

## AVL insertion flow

```mermaid
flowchart TD
    A[Insert key as in a BST] --> B[Update node height]
    B --> C[BF = left height - right height]
    C --> D{"Is BF > 1 or < -1?"}
    D -- No --> E[Return node]
    D -- Yes --> F{Which case?}
    F -- LL --> G[Rotate right]
    F -- RR --> H[Rotate left]
    F -- LR --> I[Rotate left, then right]
    F -- RL --> J[Rotate right, then left]
    G --> K[Return new subtree root]
    H --> K
    I --> K
    J --> K
```

## BFS algorithm
1. Mark the start vertex as visited and add it to a queue.
2. Remove the front vertex and process it.
3. Mark each unvisited neighbour as visited and add it to the queue.
4. Repeat steps 2-3 until the queue is empty.

## DFS algorithm
1. Mark the current vertex as visited and process it.
2. Apply DFS to each unvisited neighbour.
3. Backtrack when no unvisited neighbours remain.
