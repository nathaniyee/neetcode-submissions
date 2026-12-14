from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        islands = 0
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in visited:
                    islands += 1

                    # bfs time
                    queue = deque([(r, c)])
                    visited.add((r, c))

                    while queue:
                        row, col = queue.popleft()
                        for dr, dc in directions:
                            new_r = row + dr
                            new_c = col + dc

                            if 0 <= new_r < len(grid) and 0 <= new_c < len(grid[0]) and grid[new_r][new_c] == '1' and (new_r, new_c) not in visited:
                                visited.add((new_r, new_c))
                                queue.append((new_r, new_c))

        return islands