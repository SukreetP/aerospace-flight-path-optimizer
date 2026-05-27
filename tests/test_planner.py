import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / 'src'))
from environment import FlightEnvironment, NoFlyZone
from planner import astar, estimate_fuel

def test_astar_finds_route():
    env = FlightEnvironment(30, 30, (0, 0), (29, 29), [NoFlyZone(15, 15, 3)])
    path = astar(env)
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (29, 29)
    assert estimate_fuel(path) > 0
