class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        minutes = 0
        visited = set()
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        queue = deque([])

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    fresh += 1
                if grid[row][col] == 2:
                    queue.append((row,col))
                    visited.add((row,col))

        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in directions:
                    nr = dr + r
                    nc = dc + c
                    if nr >= 0 and nc >= 0 and nr < ROWS and nc < COLS and grid[nr][nc] == 1 and (nr,nc) not in visited:
                        fresh -= 1
                        queue.append((nr,nc))
                        visited.add((nr,nc))
            minutes += 1

        if fresh == 0:
            return minutes
        return -1