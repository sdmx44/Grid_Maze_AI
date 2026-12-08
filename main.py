#!/usr/bin/env python
# main.py - Runs BFS and DFS on every sample maze (plus a random one)

import sys

import maze as m
from bfs import bfs
from dfs import dfs

ALGORITHMS = [("BFS", bfs), ("DFS", dfs)]


def solve(maze_info):
    """Run every algorithm on one maze, print results, return summary rows."""
    grid = maze_info["grid"]

    if not m.validate_maze(grid):
        print(f"\n[!] '{maze_info['name']}' is not a valid maze - skipped.")
        return []

    start = m.find_start_position(grid)
    goal = m.find_goal_position(grid)
    rows = []

    for name, algorithm in ALGORITHMS:
        path, visited = algorithm(grid, start, goal)

        if path is None:
            print(f"\n{name}: no path found for '{maze_info['name']}' "
                  f"({visited} cells visited)")
            rows.append((maze_info["name"], name, "no path", "-", visited))
            continue

        print(f"\n{name} solution ({len(path) - 1} steps, {visited} cells visited)")
        m.print_maze_solution(maze_info, path)
        rows.append((maze_info["name"], name, "found", len(path) - 1, visited))

    return rows


def print_summary(rows):
    print("\n" + "=" * 60)
    print(f" {'Maze':<22}{'Algo':<6}{'Result':<10}{'Steps':<8}{'Visited'}")
    print("-" * 60)
    for maze_name, algo, result, steps, visited in rows:
        print(f" {maze_name:<22}{algo:<6}{result:<10}{str(steps):<8}{visited}")  # noqa: RUF010
    print("=" * 60)


def main():
    mazes = list(m.SAMPLE_MAZES)
    mazes.append(m.create_random_maze(8, 8, 0.25))  # random mazes may be unsolvable

    summary = []
    for maze_info in mazes:
        summary.extend(solve(maze_info))

    print_summary(summary)


if __name__ == "__main__":
    sys.exit(main())
