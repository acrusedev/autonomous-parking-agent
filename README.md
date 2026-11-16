# Autonomous Parking Agent

The goal of the projet is to develop an autonomous parking agent capable of parallel parking cars in CARLA environment.

## Environment (Windows)

Use Python 3.10 (64-bit) and CARLA **0.9.16** for both the simulator and
the Python client. The client is pinned in `pyproject.toml` and `uv.lock`.
Official packages: https://pypi.org/project/carla/0.9.16/

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
from the project directory:

```powershell
uv python install 3.10
uv sync --locked
```

VS Code is configured to use `.venv/Scripts/python.exe`. If another interpreter
was selected previously, choose this interpreter with **Python: Select Interpreter**.

Start the CARLA 0.9.16 server in a separate PowerShell terminal (adjust the
path to your installation):

```powershell
& "$env:USERPROFILE\Desktop\carla\CarlaUE4.exe" -quality-level=Low
```

Wait for the map to load, then check the connection on the default port 2000:

```powershell
uv run --locked python -c "import carla; c = carla.Client('127.0.0.1', 2000); c.set_timeout(20.0); print('Client:', c.get_client_version()); print('Server:', c.get_server_version()); print('Map:', c.get_world().get_map().name)"
uv run --locked autonomous-parking-agent
```

Both versions should report `0.9.16`. The Python package contains the client
API; the simulator must be installed and running separately.

To regenerate CARLA editor stubs after changing the client version:

```powershell
uv run --with mypy==2.4.1 python tools/generate_carla_stubs.py
```

Generated stubs in `typings/` provide editor hints; some argument and property
types are incomplete.

## Road environment for parallel parking

```powershell
uv run --locked autonomous-parking-agent
```

This loads `Town03_Opt` with the original road meshes, materials, markings,
sidewalks, curbs, traffic signals and signs. Ground, decals, street lights,
props and walls are retained. Building, foliage and parked-vehicle layers
are not loaded; remaining objects tagged as buildings or vegetation are
also hidden. The whole road network remains loaded.

The spectator is placed at **road 19, lane -2, s=25 m**, a straight, flat
51.73 m street with a 3.5 m driving lane and a separate 3.5 m parking lane
in each direction. The parking lane centre is approximately
`(-38.28, -142.59, 0)` in CARLA coordinates. A shoulder/curb strip separates
parking from the sidewalk. No training cars are spawned by this command.

The installed OpenDRIVE maps were inspected to choose this location:
Town01/02 have no parking/shoulder lanes at least 2 m wide; Town03 has a
straight street with explicit parking lanes; the straight parking section
in Town05 road 5 has more driving lanes; Town10HD has shoulder lanes but
no qualifying explicit parking lane beside a driving lane on the sampled
non-junction roads at least 50 m long. Town04's wide shoulders are mainly
on larger roads, without explicit parking lanes meeting those criteria.

Layer control follows the
[CARLA layered-map API](https://carla.readthedocs.io/en/0.9.16/core_map/#layered-maps).

## Separate OpenDRIVE parking exercise

`test.xodr` defines a flat, straight 150 m street with two 3.5 m driving
lanes, a 2.5 m parking lane on the right, and 2 m sidewalks on both sides.
This is a controlled baseline for parallel parking experiments, with no
intersections or moving traffic. The street has open ends; keep episodes
near the parking exercise at road coordinate `s=75 m`.

With CARLA 0.9.16 running, create the map and exercise:

```powershell
uv run --locked parking-scene
uv run --locked parking-scene --gap-length 6.0
```

Each run replaces the current CARLA world. It places two stationary Tesla
Model 3 cars in the parking lane and a blue agent car alongside the front
car. The default free gap is 7 m, measured between the cars' bounding boxes;
`--gap-length` accepts 5.5 to 12 m. The spectator looks down at the exercise.
The target centre in CARLA coordinates is `(75, 4.75, 0)`, with yaw 0 degrees.

Cars remain in the simulation after the command exits. The agent car has
`role_name=hero` and its handbrake engaged. Your controller must release it
before driving. Parked cars have physics disabled so they remain fixed
obstacles. This command prepares the scene; it does not implement the
parking controller, observations, rewards, or episode termination.

OpenDRIVE defines the road geometry; the Python scenario adds the vehicles.
The `autonomous-parking-agent` command loads the separate Town03 environment
described above; it does not read `test.xodr` or `map.xodr`.
Standalone generation follows the
[CARLA OpenDRIVE workflow](https://carla.readthedocs.io/en/0.9.16/adv_opendrive/).
