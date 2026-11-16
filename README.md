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

This loads `Town05_Opt` with the original road meshes, materials, markings,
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
