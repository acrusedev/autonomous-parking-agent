# Autonomous Parking Agent

Projekt środowiska Gymnasium i agenta SAC do wyszukiwania miejsca oraz
parkowania równoległego w CARLA 1.0. Polityka korzysta z LiDAR-u, ośmiu
krótkich pomiarów odległości, telemetrii ego i jawnego stanu adaptera
kierunku. Kamery semantyczne nie są wejściem agenta.

Projekt jest rozwijany jako praca inżynierska. Aktualny kod zawiera pierwszą
kompletną ścieżkę od scenariusza CARLA, przez środowisko Gymnasium, do treningu
i ewaluacji SAC. Skuteczność uczenia oraz wykonalność całego rozkładu scen
wymagają jeszcze walidacji eksperymentalnej. Kontrakt projektu i kryteria
kolejnych etapów opisuje [`PLAN.md`](PLAN.md).

## Wymagania

- Windows 64-bit;
- Python 3.15;
- [uv](https://docs.astral.sh/uv/);
- CARLA 1.0 (UE 5.8);
- lokalny wheel `wheels/carla-1.0-cp315-cp315-win_amd64.whl`;
- osobno uruchomiony `CarlaUnreal.exe`, domyślnie na porcie 2000.

Wheel klienta nie jest publikowany w PyPI. Skopiuj go z paczki CARLA 1.0 przed
wykonaniem synchronizacji:

```powershell
New-Item -ItemType Directory -Force wheels | Out-Null
Copy-Item "<CARLA_1.0>\PythonAPI\carla\dist\carla-1.0-cp315-cp315-win_amd64.whl" wheels\
```

Następnie z katalogu projektu zainstaluj interpreter i zależności:

```powershell
uv python install 3.15
uv sync --locked
```

Interpreter dla VS Code:

```text
.venv/Scripts/python.exe
```

Nie uruchamiaj w tym repozytorium poleceń `python` ani `pytest` poza
`uv run --locked ...`. Mogłyby użyć innego interpretera albo innej wersji
klienta CARLA.

## Sprawdzenie CARLA

Uruchom serwer z paczki Windows CARLA 1.0 w osobnym terminalu, na przykład:

```powershell
& "<CARLA_1.0>\CarlaUnreal.exe" -quality-level=Low
```

Po załadowaniu mapy sprawdź połączenie:

```powershell
uv run --locked python -c "import carla; c = carla.Client('127.0.0.1', 2000); c.set_timeout(120.0); print('Client:', c.get_client_version()); print('Server:', c.get_server_version())"
```

Wersje klienta i serwera muszą być zgodne i pochodzić z instalacji CARLA 1.0.
Błąd połączenia, timeout albo różne wersje oznaczają awarię infrastruktury —
nie należy wtedy rozpoczynać treningu. W pierwszej kolejności zrestartuj
`CarlaUnreal.exe` i sprawdź port 2000.

## Aktualny scenariusz

Środowisko ładuje mapę `Town05_Opt`, tworzy jeden pojazd ego i wypełnia prostą
aleję parkingową statycznymi pojazdami, pozostawiając dokładnie jedną losowaną
lukę. `reset()` zwraca użyty seed scenariusza, `run.json` zapisuje seed procesu
treningowego, a ewaluacja zapisuje seed każdego epizodu. Dokładna geometria
luki służy wyłącznie nagrodzie oraz ocenie sukcesu; nie trafia do obserwacji
polityki.

Jest to obecny generator bazowy, a nie deklaracja generalizacji na wszystkie
ulice lub mapy CARLA.

## Diagnostyka środowiska

Losowe, spójne sterowanie bez uczenia:

```powershell
uv run --locked parking-random-agent --episodes 1 --log-every 5
```

Z podglądem chmury LiDAR:

```powershell
uv run --locked parking-random-agent --episodes 1 --lidar-preview
```

Sprawdzenie kontraktu Gymnasium i Stable-Baselines3:

```powershell
uv run --locked parking-check-env
```

Checker przeładowuje mapę i wykonuje kilka losowych kroków. CARLA musi działać.

Testy niewymagające serwera:

```powershell
uv run --locked python -m unittest discover -s tests -v
```

Te testy sprawdzają logikę sterowania, obserwacji, konfiguracji, modelu i
krótki smoke test SAC. Nie zastępują testu integracyjnego z działającym
serwerem CARLA.

## Trening SAC

Krótki test całej ścieżki treningowej:

```powershell
uv run --locked parking-train `
  --timesteps 1000 `
  --learning-starts 100 `
  --buffer-size 5000 `
  --checkpoint-freq 500
```

Pierwszy właściwy przebieg:

```powershell
uv run --locked parking-train --timesteps 100000 --seed 42
```

Domyślne ustawienia:

- SAC z `MultiInputPolicy`;
- decyzje 10 Hz, fizyka 20 Hz;
- replay buffer 50 000 przejść;
- rozgrzewka 5 000 przejść;
- batch 128;
- `gamma=0.9967`;
- automatyczna temperatura entropii;
- checkpoint co 10 000 decyzji.

Artefakty trafiają do `runs/sac-<czas>-seed<seed>/`:

- `run.json` — konfiguracja, wersje i stan repozytorium;
- `monitor.csv` — zwroty i długości epizodów;
- `checkpoints/` — modele i replay buffery;
- `final_model.zip`;
- `final_replay_buffer.pkl`.

Wznowienie:

```powershell
uv run --locked parking-train `
  --resume runs/<run>/final_model.zip `
  --replay-buffer runs/<run>/final_replay_buffer.pkl `
  --timesteps 50000
```

Wersja przypięta obecnie dla Windows to PyTorch `2.15.0+cpu`. Dla niewielkiej
sieci liczbowej pozwala uruchomić cały przepływ i pozostawia VRAM dla CARLA,
ale rzeczywistą przepustowość treningu trzeba zmierzyć. Opcja `--device`
pozwala wybrać CUDA dopiero po zainstalowaniu zgodnego wheela PyTorch i
ponownym wygenerowaniu lockfile przez `uv`.

## Ewaluacja

Ewaluacja używa zamrożonego modelu, akcji deterministycznych i osobnego
zakresu seedów:

```powershell
uv run --locked parking-evaluate `
  runs/<run>/final_model.zip `
  --episodes 20 `
  --follow
```

Opcjonalnie:

```powershell
uv run --locked parking-evaluate `
  runs/<run>/final_model.zip `
  --episodes 5 `
  --follow `
  --lidar-preview
```

Wynik jest domyślnie zapisywany obok modelu jako
`evaluation-<czas>.json`. Zawiera liczbę sukcesów, kolizji i timeoutów,
skuteczność, średni zwrot oraz wynik każdego epizodu. Domyślny początek seedów
ewaluacyjnych to `1_000_000`, aby nie pokrywały się z typowymi seedami
treningowymi. Inną ścieżkę można podać przez `--output`.

## Kontrakt środowiska

Akcja:

```text
(signed_throttle, brake, steer)
signed_throttle ∈ [-1, 1]
brake          ∈ [0, 1]
steer          ∈ [-1, 1]
```

Znak `signed_throttle` żąda kierunku, a wartość bezwzględna oznacza gaz.
Adapter hamuje przed zmianą `reverse`; hamulec ma pierwszeństwo przed gazem.

Obserwacja:

- `parking`: 8 odległości w `[0, 1]`;
- `lidar`: 4 pasma wysokości × 72 sektory w `[0, 1]`;
- `telemetry`: znormalizowana prędkość wzdłużna, boczna i obrotowa;
- `last_action`: ostatnia akcja wybrana przez politykę;
- `adapter`: bieżący kierunek, oczekująca zmiana oraz ostatnio wykonany gaz,
  hamulec, skręt i kierunek.

Jedna decyzja polityki obejmuje dwa kroki fizyki po 0,05 s. Kolizja jest
sprawdzana po każdym z nich. `terminated=True` oznacza sukces albo kolizję,
a limit 120 sekund symulacji daje `truncated=True`. Błędy CARLA i sensorów są
wyjątkami, a nie porażkami RL.

Aktualna nagroda jest punktem startowym do kalibracji: koszt czasu,
potencjał odległości/orientacji, `+100` za sukces i `-100` za kolizję.
Gotowość techniczna do treningu nie gwarantuje, że ten rozkład od razu nauczy
pełnego wyszukiwania i parkowania; wyniki należy oceniać na oddzielnych seedach.

## Narzędzia deweloperskie

Stuby typów CARLA znajdują się w `typings/`. Po celowej zmianie wersji klienta
można je odtworzyć poleceniem:

```powershell
uv run --locked --with mypy==2.4.1 python tools/generate_carla_stubs.py
```

Nie edytuj ręcznie `uv.lock`; zależności aktualizuj poleceniami `uv`.
