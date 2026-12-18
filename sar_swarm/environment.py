import random

# Cell states on the map
OPEN = 0
OBSTACLE = 1
SURVIVOR = 2

class GridEnvironment:
    def __init__(self, rows=15, cols=20, num_obstacles=30, num_survivors=6):
        self.rows = rows
        self.cols = cols
        # Create a 2D list (rows x cols) filled with OPEN cells
        self.grid = [[OPEN for _ in range(cols)] for _ in range(rows)]

        self._place_items(OBSTACLE, num_obstacles)
        self._place_items(SURVIVOR, num_survivors)

    def _place_items(self, item_type, count):
        placed = 0
        while placed < count:
            r = random.randint(0, self.rows - 1)
            c = random.randint(0, self.cols - 1)
            # Keep corners clear so agents never spawn trapped inside a wall
            if (r, c) not in [(0, 0), (0, self.cols-1), (self.rows-1, 0), (1, 1), (self.rows-2, self.cols-2)]:
                if self.grid[r][c] == OPEN:
                    self.grid[r][c] = item_type
                    placed += 1

    def is_walkable(self, r, c):
        # Check grid boundaries and ensure the cell is not a wall
        if 0 <= r < self.rows and 0 <= c < self.cols:
            return self.grid[r][c] != OBSTACLE
        return False

    def get_survivors(self):
        # Return a list of (row, col) coordinates for all remaining survivors
        survivors = []
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == SURVIVOR:
                    survivors.append((r, c))
        return survivors
        