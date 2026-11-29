class Solution:
    def dfs(self, grid, r, c):
        grid[r][c] = '0'
        rows = []
        cols = []
        if 0 < r: 
            rows.append(r - 1)
        if r < len(grid) - 1:
            rows.append(r + 1)
        if c > 0:
            cols.append(c - 1)
        if c < len(grid[0]) - 1:
            cols.append(c + 1)
        for i in rows:
            if grid[i][c] == '1':
                self.dfs(grid, i, c)
        for j in cols:
            if grid[r][j] == '1':
                self.dfs(grid, r, j)

            

    def numIslands(self, grid: List[List[str]]) -> int:
            counter = 0
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    if grid[i][j] == '1':
                        self.dfs(grid, i, j)
                        counter += 1
            return counter
