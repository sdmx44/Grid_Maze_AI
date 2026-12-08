
# dfs.py - Depth-First Search (finds *a* path, not necessarily the shortest)

from maze import get_valid_neighbors, find_symbol

def dfs(grid, start, goal):
    """Return (path, visited_count). path is None if no route exists."""
    if start is None or goal is None:
        return None, 0

    stack = [(start, [start])]
    visited = set()

    while stack:
        current, path = stack.pop()  # Newest item first (LIFO)

        if current in visited:
            continue
        visited.add(current)  # Mark on expansion => true depth-first order

        if current == goal:
            return path, len(visited)

        # Reversed so the first neighbor is explored first
        for nxt in reversed(get_valid_neighbors(grid, current)):
            if nxt not in visited:
                stack.append((nxt, path + [nxt]))

    return None, len(visited)  # No path found


if __name__ == "__main__":
    sample_grid = [
        ["S", ".", "#", "."],
        [".", ".", "#", "."],
        ["#", ".", ".", "G"],
    ]

    start = find_symbol(sample_grid, "S")
    goal = find_symbol(sample_grid, "G")
    result, visited_count = dfs(sample_grid, start, goal)

    print("Start:", start)
    print("Goal:", goal)
    print("Path:", result)
    print("Visited cells:", visited_count)
