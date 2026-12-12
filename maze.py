from random import random

# Sample Mazes

SAMPLE_MAZES = [
    {
        "name": "Simple Maze",
        "description": "A basic 6x6 maze with a direct path",
        "grid": [
            ['S', '.', '.', '.', '.', '.'],
            ['#', '#', '.', '#', '#', '.'],
            ['#', '.', '.', '.', '.', '#'],
            ['#', '#', '#', '.', '#', '.'],
            ['#', '.', '#', '.', '#', 'G'],
            ['.', '.', '.', '.', '.', '.']
        ]
    },
    {
        "name": "Twisted Path",
        "description": "A maze requiring a more complex pathfinding route",
        "grid": [
            ['S', '#', '.', '.', '.', 'G'],
            ['.', '.', '.', '.', '.', '.'],
            ['#', '#', '.', '#', '.', '#'],
            ['#', '.', '.', '.', '#', '.'],
            ['#', '#', '#', '.', '#', '.'],
            ['.', '.', '.', '.', '.', '.']
        ]
    },
    {
        "name": "Corner Challenge",
        "description": "A maze with a tight corner section",
        "grid": [
            ['S', '.', '.', '.', '.', 'G'],
            ['#', '#', '.', '#', '.', '.'],
            ['#', '.', '.', '#', '.', '.'],
            ['#', '.', '#', '.', '#', '.'],
            ['#', '.', '.', '.', '#', '.'],
            ['.', '#', '#', '#', '.', '.']
        ]
    },
    {
        "name": "Open Space",
        "description": "A mostly open maze with minimal walls",
        "grid": [
            ['S', '.', '#', '.', 'G', '.'],
            ['#', '.', '.', '.', '.', '.'],
            ['.', '#', '.', '.', '#', '.'],
            ['.', '.', '#', '.', '.', '.'],
            ['.', '.', '.', '.', '#', '.'],
            ['.', '.', '.', '.', '.', '.']
        ]
    }
]


# Helper Functions

def get_valid_neighbors(grid, position):
    row, col = position
    neighbors = []

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc

        if (
            0 <= new_row < len(grid)
            and 0 <= new_col < len(grid[0])
            and grid[new_row][new_col] != '#'
        ):
            neighbors.append((new_row, new_col))

    return neighbors


def find_symbol(grid, target):
    for row_idx, row in enumerate(grid):
        for col_idx, cell in enumerate(row):
            if cell == target:
                return (row_idx, col_idx)
    return None


def find_start_position(grid):
    position = find_symbol(grid, 'S')

    if position is None:
        raise ValueError("Start position (S) not found in grid")

    return position


def find_goal_position(grid):
    position = find_symbol(grid, 'G')

    if position is None:
        raise ValueError("Goal position (G) not found in grid")

    return position


def get_grid_dimensions(grid):
    if len(grid) > 0:
        return len(grid), len(grid[0])

    return 0, 0


# Validation

def validate_maze(grid):
    if not grid or not grid[0]:
        return False

    if any(len(row) != len(grid[0]) for row in grid):
        return False

    valid_cells = ['S', 'G', '#', '.']

    for row in grid:
        for cell in row:
            if cell not in valid_cells:
                return False

    start_count = sum(row.count('S') for row in grid)
    goal_count = sum(row.count('G') for row in grid)

    return start_count == 1 and goal_count == 1


# Printing Functions

def print_grid(grid, title="Maze"):
    print(f"\n{'=' * 50}")
    print(f" {title}")
    print(f"{'=' * 50}")

    for row in grid:
        print(" ".join(row))

    print(f"{'=' * 50}\n")


def grid_with_path(grid, path):
    """Return a copy of the grid with the path marked using '*'."""
    result_grid = [row[:] for row in grid]

    for row, col in path[1:-1]:
        if 0 <= row < len(result_grid) and 0 <= col < len(result_grid[0]):
            result_grid[row][col] = '*'

    return result_grid


def print_maze_solution(maze_info, path):
    start_pos = find_start_position(maze_info["grid"])
    goal_pos = find_goal_position(maze_info["grid"])

    rows, cols = get_grid_dimensions(maze_info["grid"])

    print(f"\n{'=' * 60}")
    print(f" {maze_info['name']}")
    print(f" {'-' * 60}")
    print(f" Description: {maze_info['description']}")
    print(f" Dimensions: {rows}x{cols}")
    print(f" Start Position (S): {start_pos}")
    print(f" Goal Position (G): {goal_pos}")

    modified_grid = grid_with_path(maze_info["grid"], path)
    print_grid(modified_grid, maze_info['name'])

    return modified_grid


# Random Maze

def create_random_maze(width=6, height=6, wall_density=0.3):
    if width < 2 or height < 1:
        raise ValueError("Invalid maze dimensions")

    if not 0 <= wall_density <= 1:
        raise ValueError("Wall density must be between 0 and 1")

    grid = [
        [
            '#' if random() < wall_density else '.'
            for _ in range(width)
        ]
        for _ in range(height)
    ]

    grid[0][0] = 'S'
    grid[height - 1][width - 1] = 'G'

    return {
        "name": f"Random Maze {width}x{height}",
        "description": f"Random maze with approximately {wall_density*100}% wall density",
        "grid": grid
    }
