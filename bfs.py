# bfs.py - Breadth-First Search (finds the shortest path)

from collections import deque

from maze import get_valid_neighbors


def bfs(grid, start, goal):
    """Return (path, visited_count). path is None if no route exists."""
    if start is None or goal is None:
        return None, 0

    if start == goal:
        return [start], 1

    queue = deque([(start, [start])])
    visited = {start}  # Set gives O(1) lookups

    while queue:
        current, path = queue.popleft()  # Oldest item first (FIFO)

        if current == goal:
            return path, len(visited)

        for nxt in get_valid_neighbors(grid, current):
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return None, len(visited)  # No path found
