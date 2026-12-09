class Game:
    def __init__(self, rows, cols):
        """Create an empty grid with given number of rows and columns."""
        self.rows = rows
        self.cols = cols
        self.grid = [([False] * cols) for _ in range(rows)]

    def tick(self):
        """Advance the grid by one generation."""
        pass

    def change_tile(self, row, col):
        """Switch the tile state at given position."""
        self.grid[row][col] = not self.grid[row][col]

    def get_tile(self, row, col) -> bool:
        """Get current value of the tile at given postion."""
        return self.grid[row][col]