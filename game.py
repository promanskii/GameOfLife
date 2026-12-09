class Game:
    def __init__(self, rows, cols):
        """Create an empty grid with given number of rows and columns."""
        #+2 added for padding
        self.rows = rows
        self.cols = cols
        self.grid = [([False] * (self.cols + 2)) for _ in range((self.rows + 2))]

    def tick(self):
        """Advance the grid by one generation."""
        DIRS = [(-1,-1), (-1, 0), (-1, 1), (0,-1), (0, 1), (1, -1), (1, 0), (1, 1)]
        new_grid = [r.copy() for r in self.grid]

        for row in range(1, (self.rows + 2) - 1):
            for col in range(1, (self.cols + 2) - 1):
                alive_neighbours = 0
                for dr, dc in DIRS:
                    if self.grid[row + dr][col + dc]: alive_neighbours += 1
                if self.grid[row][col] and (alive_neighbours < 2 or alive_neighbours > 3):
                    new_grid[row][col] = False
                elif not self.grid[row][col] and alive_neighbours == 3:
                    new_grid[row][col] = True
        self.grid = new_grid
                
    def change_tile(self, row, col):
        """Toggle the tile state at given position."""
        row, col = row + 1, col + 1
        self.grid[row][col] = not self.grid[row][col]

    def get_tile(self, row, col) -> bool:
        """Get current value of the tile at given position."""
        row, col = row + 1, col + 1
        return self.grid[row][col]