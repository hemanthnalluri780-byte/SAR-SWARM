import random
from sar_swarm.environment import SURVIVOR, OPEN

class SearchAgent:
    def __init__(self, name, agent_type, row, col, color):
        self.name = name
        self.agent_type = agent_type  # "Drone" or "Ground"
        self.row = row
        self.col = col
        self.color = color
        self.found_count = 0
        self.path = []        # Used in V2 for A* routes
        self.zone_cols = None # Used in V3 for assigned search columns

    def move_random(self, env):
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        random.shuffle(directions)

        for dr, dc in directions:
            new_r, new_c = self.row + dr, self.col + dc
            # Drones fly over obstacles; Ground robots cannot walk through walls
            if self.agent_type == "Drone":
                if 0 <= new_r < env.rows and 0 <= new_c < env.cols:
                    self.row, self.col = new_r, new_c
                    break
            else:
                if env.is_walkable(new_r, new_c):
                    self.row, self.col = new_r, new_c
                    break

    def check_rescue(self, env):
        if env.grid[self.row][self.col] == SURVIVOR:
            env.grid[self.row][self.col] = OPEN
            self.found_count += 1
            print(f"[RESCUE] {self.name} found a survivor at ({self.row}, {self.col})!")
            