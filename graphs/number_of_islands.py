"""Number of Islands.

Problem: in a grid of "1" (land) and "0" (water), count connected groups of
land cells, where connection is horizontal or vertical.

Approach: scan the grid; on unvisited land, flood-fill the island iteratively
(stack-based DFS, so large grids don't hit the recursion limit) and count it.

Complexity: O(rows * cols) time and space.
"""


def num_islands(grid: list[list[str]]) -> int:
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    seen: set[tuple[int, int]] = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                count += 1
                stack = [(r, c)]
                seen.add((r, c))
                while stack:
                    y, x = stack.pop()
                    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if (
                            0 <= ny < rows
                            and 0 <= nx < cols
                            and grid[ny][nx] == "1"
                            and (ny, nx) not in seen
                        ):
                            seen.add((ny, nx))
                            stack.append((ny, nx))
    return count
