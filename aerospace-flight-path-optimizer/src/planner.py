import heapq
from math import hypot
from typing import Dict, List, Optional, Tuple
from environment import FlightEnvironment, Point

MOVES = [(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]

def heuristic(a: Point, b: Point) -> float:
    return hypot(a[0] - b[0], a[1] - b[1])

def wind_cost(move: tuple[int, int], wind: tuple[float, float]) -> float:
    # Flying against wind is more expensive, flying with wind is cheaper.
    dot = move[0] * wind[0] + move[1] * wind[1]
    return max(0.2, 1.0 - 0.08 * dot)

def astar(env: FlightEnvironment) -> Optional[List[Point]]:
    open_set: list[tuple[float, Point]] = [(0.0, env.start)]
    came_from: Dict[Point, Point] = {}
    g_score: Dict[Point, float] = {env.start: 0.0}

    while open_set:
        _, current = heapq.heappop(open_set)
        if current == env.goal:
            return reconstruct(came_from, current)

        for dx, dy in MOVES:
            nxt = (current[0] + dx, current[1] + dy)
            if not env.is_valid(nxt):
                continue
            step = hypot(dx, dy) * wind_cost((dx, dy), env.wind_vector)
            tentative = g_score[current] + step
            if tentative < g_score.get(nxt, float('inf')):
                came_from[nxt] = current
                g_score[nxt] = tentative
                priority = tentative + heuristic(nxt, env.goal)
                heapq.heappush(open_set, (priority, nxt))
    return None

def reconstruct(came_from: Dict[Point, Point], current: Point) -> List[Point]:
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path

def estimate_fuel(path: List[Point], base_rate: float = 0.8) -> float:
    if not path or len(path) < 2:
        return 0.0
    distance = sum(heuristic(path[i], path[i+1]) for i in range(len(path)-1))
    return round(distance * base_rate, 2)
