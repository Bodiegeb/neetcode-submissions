class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        fresh_fruit = 0
        minutes = 0
        queue = deque()
        seen = set()
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1:
                    fresh_fruit += 1
                if grid[row][col] == 2:
                    queue.append((row,col))
                    seen.add((row,col))
        # Count all fresh fruit
        # Count all rotten fruit

        while queue and fresh_fruit > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                
                for dr,dc in directions:
                    nr = r + dr
                    nc = c + dc
                    if nr >= 0 and nc >= 0 and nr < ROWS and nc < COLS and (nr,nc) not in seen and grid[nr][nc] == 1:
                        fresh_fruit -= 1
                        seen.add((nr,nc))
                        queue.append((nr,nc))
            minutes += 1
        
        if fresh_fruit == 0:
            return minutes
        return -1

        # BFS on each layer of rotten fruit
        # Check if all fresh fruit are gone