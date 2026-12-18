from sar_swarm.pathfinding import astar_search

def assign_zones(agents, total_cols):
    zone_width = total_cols // len(agents)
    for i, agent in enumerate(agents):
        start_col = i * zone_width
        end_col = total_cols - 1 if i == len(agents) - 1 else (i + 1) * zone_width - 1
        agent.zone_cols = (start_col, end_col)

def step_coordinated_agent(agent, env):
    survivors = env.get_survivors()
    if not survivors:
        return

    zone_survivors = [
        s for s in survivors
        if agent.zone_cols[0] <= s[1] <= agent.zone_cols[1]
    ]

    targets = zone_survivors if zone_survivors else survivors
    closest = min(targets, key=lambda s: abs(s[0] - agent.row) + abs(s[1] - agent.col))

    can_fly = (agent.agent_type == "Drone")
    path = astar_search(env, (agent.row, agent.col), closest, can_fly=can_fly)

    if path:
        agent.path = path
        next_step = path[0]
        agent.row, agent.col = next_step[0], next_step[1]
    else:
        agent.move_random(env)
        