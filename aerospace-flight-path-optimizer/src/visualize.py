from pathlib import Path
import matplotlib.pyplot as plt
from environment import FlightEnvironment

def plot_path(env: FlightEnvironment, path, output='outputs/flight_path.png'):
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_xlim(0, env.width)
    ax.set_ylim(0, env.height)
    ax.set_title('Optimized Aerospace Flight Path')
    ax.set_xlabel('X distance')
    ax.set_ylabel('Y distance')

    for zone in env.no_fly_zones:
        circle = plt.Circle((zone.x, zone.y), zone.radius, fill=False, linewidth=2)
        ax.add_patch(circle)
        ax.text(zone.x, zone.y, 'No-fly zone', ha='center')

    if path:
        xs, ys = zip(*path)
        ax.plot(xs, ys, marker='o', markersize=2)
    ax.scatter([env.start[0]], [env.start[1]], marker='s', s=90, label='Start')
    ax.scatter([env.goal[0]], [env.goal[1]], marker='*', s=160, label='Goal')
    ax.legend()
    fig.tight_layout()
    fig.savefig(output)
    return output
