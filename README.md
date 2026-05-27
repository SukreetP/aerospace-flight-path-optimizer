# Aerospace Flight Path Optimizer

A clean Python project that simulates and optimizes a 2D aircraft/drone route from a start point to a destination while avoiding no-fly zones and considering wind and fuel cost.

## Why this project matters
This project demonstrates aerospace-style simulation, path planning, optimization, and engineering visualization. It is useful for roles related to aerospace software, robotics, autonomy, simulation, and AI-assisted planning.

## Features
- 2D flight environment with start, goal, and circular no-fly zones
- A* path planning on a grid
- Wind-aware movement cost
- Fuel-cost estimation
- Matplotlib visualization
- Unit tests

## Tech Stack
Python, NumPy, Matplotlib, Pytest

## Quick Start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
pytest
```

## Example Output
The script creates an optimized route and saves a plot to `outputs/flight_path.png`.

## GitLab Upload
```bash
git init
git add .
git commit -m "Initial aerospace flight path optimizer"
git branch -M main
git remote add origin <your-gitlab-repo-url>
git push -u origin main
```
