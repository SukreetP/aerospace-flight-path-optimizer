from dataclasses import dataclass
from math import hypot
from typing import Iterable, Tuple

Point = Tuple[int, int]

@dataclass(frozen=True)
class NoFlyZone:
    x: int
    y: int
    radius: int

    def contains(self, point: Point) -> bool:
        return hypot(point[0] - self.x, point[1] - self.y) <= self.radius

@dataclass
class FlightEnvironment:
    width: int
    height: int
    start: Point
    goal: Point
    no_fly_zones: Iterable[NoFlyZone]
    wind_vector: tuple[float, float] = (1.5, 0.2)

    def in_bounds(self, point: Point) -> bool:
        x, y = point
        return 0 <= x < self.width and 0 <= y < self.height

    def is_blocked(self, point: Point) -> bool:
        return any(zone.contains(point) for zone in self.no_fly_zones)

    def is_valid(self, point: Point) -> bool:
        return self.in_bounds(point) and not self.is_blocked(point)
