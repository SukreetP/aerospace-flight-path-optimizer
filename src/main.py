from environment import FlightEnvironment, NoFlyZone
from planner import astar, estimate_fuel
from visualize import plot_path

def main():
    env = FlightEnvironment(
        width=80,
        height=60,
        start=(5, 5),
        goal=(72, 52),
        no_fly_zones=[NoFlyZone(30, 25, 9), NoFlyZone(52, 38, 8)],
        wind_vector=(1.2, -0.4),
    )
    path = astar(env)
    if not path:
        raise RuntimeError('No feasible route found')
    print(f'Path points: {len(path)}')
    print(f'Estimated fuel: {estimate_fuel(path)} kg-equivalent')
    print(f'Plot saved to: {plot_path(env, path)}')

if __name__ == '__main__':
    main()
