import pygame
from sar_swarm.environment import GridEnvironment, OBSTACLE, SURVIVOR
from sar_swarm.agents import SearchAgent
from sar_swarm.coordination import assign_zones, step_coordinated_agent

CELL_SIZE = 35
ROWS, COLS = 15, 20
WIDTH, HEIGHT = COLS * CELL_SIZE, ROWS * CELL_SIZE

WHITE = (245, 245, 245)
GRAY = (200, 200, 200)
DARK_WALL = (50, 50, 60)
GREEN_SURVIVOR = (40, 200, 90)
BLUE_DRONE = (30, 144, 255)
ORANGE_GROUND = (255, 140, 0)
PATH_LINE = (180, 220, 255)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("SAR-SWARM V3: A* Pathfinding & Zone Coordination")
    clock = pygame.time.Clock()

    env = GridEnvironment(rows=ROWS, cols=COLS, num_obstacles=35, num_survivors=8)

    agents = [
        SearchAgent("Drone 1", "Drone", 0, 1, BLUE_DRONE),
        SearchAgent("Drone 2", "Drone", 0, 5, BLUE_DRONE),
        SearchAgent("Drone 3", "Drone", 0, 9, BLUE_DRONE),
        SearchAgent("Ground Robot 1", "Ground", ROWS - 1, 13, ORANGE_GROUND),
        SearchAgent("Ground Robot 2", "Ground", ROWS - 1, 17, ORANGE_GROUND),
    ]

    assign_zones(agents, COLS)

    steps = 0
    mission_printed = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if env.get_survivors():
            steps += 1
            for agent in agents:
                step_coordinated_agent(agent, env)
                agent.check_rescue(env)
        elif not mission_printed:
            print(f"\n[COMPLETE] All survivors rescued in {steps} steps!")
            for a in agents:
                print(f" - {a.name} (Zone cols {a.zone_cols[0]}-{a.zone_cols[1]}): rescued {a.found_count}")
            mission_printed = True

        screen.fill(WHITE)
        for r in range(ROWS):
            for c in range(COLS):
                rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                if env.grid[r][c] == OBSTACLE:
                    pygame.draw.rect(screen, DARK_WALL, rect)
                elif env.grid[r][c] == SURVIVOR:
                    pygame.draw.rect(screen, GREEN_SURVIVOR, rect)
                pygame.draw.rect(screen, GRAY, rect, 1)

        for agent in agents:
            div_x = (agent.zone_cols[1] + 1) * CELL_SIZE
            pygame.draw.line(screen, (220, 100, 100), (div_x, 0), (div_x, HEIGHT), 2)

        for agent in agents:
            for pr, pc in agent.path:
                px = pc * CELL_SIZE + CELL_SIZE // 2
                py = pr * CELL_SIZE + CELL_SIZE // 2
                pygame.draw.circle(screen, PATH_LINE, (px, py), 4)

            cx = agent.col * CELL_SIZE + CELL_SIZE // 2
            cy = agent.row * CELL_SIZE + CELL_SIZE // 2
            pygame.draw.circle(screen, agent.color, (cx, cy), CELL_SIZE // 3)

        pygame.display.flip()
        clock.tick(5)

    pygame.quit()

if __name__ == "__main__":
    main()