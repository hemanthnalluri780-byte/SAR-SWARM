SAR-SWARM: Multi-Agent Search-and-Rescue Simulation

A 2D grid-based multi-agent simulation built in Python and Pygame that models coordinated search-and-rescue operations in a disaster zone using three aerial drones and two ground robots.

Key Features

• 2D Grid Environment (environment.py): Simulates open terrain, static obstacles, and randomly placed survivor targets.
• Heterogeneous Agents (agents.py): Models 3 aerial drones (which fly over obstacles) and 2 ground robots (which navigate around blocked cells).
• A Pathfinding (pathfinding.py):* Uses Manhattan distance heuristics (f = g + h) to compute shortest obstacle-free paths to targets.
• Coordinated Zone Assignment (coordination.py): Divides the map into vertical search zones to minimize redundant overlap, with dynamic fallback assistance once an agent clears its assigned zone.

Tech Stack

• Language: Python 3.14
• Libraries: Pygame-CE, NumPy, Matplotlib

How to Run Locally

1. Clone this repository and open the folder in VS Code.
2. Create and activate a virtual environment:powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
Use code with caution.
3. Install dependencies:powershell
pip install -r requirements.txt
Use code with caution.
4. Launch the simulation:powershell
python main.py
Use code with caution.

Scope & Limitations

• Software-only 2D grid simulation designed to study path planning and multi-agent coordination (not a physical hardware controller).
• Current assumptions include static obstacles, known survivor positions once assigned, and unlimited battery life.
