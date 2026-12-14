# Notatki badawcze do pracy inżynierskiej — obserwacje, pułapki i wyniki

Ten plik zbiera faktyczne obserwacje, napotkane problemy inżynierskie, decyzje projektowe oraz zmierzone wyniki z przebiegu eksperymentów w **CARLA 1.0 (UE 5.8)** z algorytmem **SAC (Stable-Baselines3)**. Ma służyć jako gotowy materiał źródłowy do rozdziałów implementacji, analizy wyników oraz dyskusji ograniczeń w pracy inżynierskiej.

> Konwencja: wszystkie podane liczby pochodzą bezpośrednio z logów (`monitor.csv`, `run.json`, buforów replay i ewaluacji `parking-evaluate`). Wariant z flagą `--diagnostic-goal-obs` jest wyraźnie oddzielony od docelowej polityki czysto sensorowej.

---

## 1. Środowisko wykonawcze, wydajność i infrastruktura (CARLA 1.0)

### 1.1. Tryb headless (`-nullrhi -nosound`) i profilowanie zasobów
- **Sprzęt:** laptop z NVIDIA RTX 3070 Laptop GPU (8 GB VRAM), Intel i7-11800H (8C/16T), 32 GB RAM, Windows 11, Python 3.15, `torch==2.15.0+cu132` (commit `47bb37b`).
- **Porównanie trybu z renderingiem vs bez renderingu (`-nullrhi -nosound` + `no_rendering_mode=True`):**
  - Z oknem renderingu: `~7645 MiB` VRAM, temperatura GPU `~87°C`, przepustowość treningu `~9.5` kroków/s.
  - W trybie `-nullrhi -nosound`: VRAM spadło do `~201–418 MiB` (**ok. 20× mniej**), temperatura GPU spadła do `58–65°C`, a przepustowość wzrosła do `~10–17` kroków/s (typowo `10–12` kroków/s w długich treningach z aktualizacjami SAC).
- **Kluczowe potwierdzenie techniczne:** wszystkie sensory potrzebne polityce i ocenie (`sensor.lidar.ray_cast`, `world.cast_ray` dla 8 czujników parkowania oraz `sensor.other.collision`) działają w pełni poprawnie bez renderingu.
- **Wąskie gardło sprzętowe:** przy `-nullrhi` RTX 3070 jest obciążona tylko w ~20–60% — głównym ograniczeniem czasu kroku (`~31–42 ms/krok`) jest CPU symulacji fizyki Unreal i raycasting LiDAR (wykonywany dwukrotnie na każdy krok decyzji `0.1 s`, ponieważ krok świata wynosi `0.05 s`). Wniosek: samo mocniejsze GPU bez równoległych instancji CARLA nie da istotnego przyspieszenia.

### 1.2. Niezawodność generatora scen (`Generator`)
- **Problem:** sporadyczne wyjątki `RuntimeError: Could not fill both sides of the lane` (np. dla seeda `3028662239`), gdy jeden wylosowany duży pojazd nie mieścił się w pozostałej części pasa, co przerywało cały trening.
- **Rozwiązanie (commit `5cfe7fd`):** wielokrotne próby doboru blueprintu w ramach pojedynczego slotu, cache wymiarów pojazdów (`_blueprint_dimensions`) oraz do 20 prób losowania `center_y` luki. Zweryfikowano 26/26 poprawnych resetów (w tym problematyczny seed `3028662239`) ze średnim czasem resetu `~406 ms`.

---

## 2. Kontrakt sterowania i pułapki martwej strefy adaptera

Polityka podejmuje decyzje z częstotliwością **10 Hz** (`0.1 s` czasu symulacji) w przestrzeni ciągłej 3D: `(signed_throttle ∈ [-1, 1], brake ∈ [0, 1], steer ∈ [-1, 1])`, bez PID i bez ukrytego kontrolera manewru.

### 2.1. Pułapka początkowego hamulca (`tanh(0) → brake = 0.50`)
- **Obserwacja:** w pierwszych testach SAC pojazd stał całkowicie nieruchomo (`przejechany dystans = 0.00 m` przez 10 000 kroków).
- **Przyczyna:** Stable-Baselines3 odwzorowuje wyjście aktora z `[-1, 1]` na `[0, 1]` dla hamulca. Dla sieci inicjalizowanej wokół `0` daje to `brake ≈ 0.50`. Przy początkowym progu priorytetu hamulca `brake_priority_threshold = 0.05`, ok. 95% losowych akcji i praktycznie 100% początkowych akcji SAC wycinało gaz do `0.0`.
- **Rozwiązanie (commit `5cfe7fd`):** podniesienie `brake_deadzone = brake_priority_threshold = 0.25` w `control.py` oraz jawna inicjalizacja biasów warstwy wyjściowej aktora (`INITIAL_THROTTLE_LOGIT_BIAS = +0.3`, `INITIAL_BRAKE_LOGIT_BIAS = -1.5`), dzięki czemu początkowa polityka rusza z miejsca i dociera do luki.

### 2.2. Płaski gradient przy zaciśniętym hamulcu i „luka w martwej strefie” (*reward loophole*)
- **Obserwacja 1 (plateau hamulca):** gdy polityka w trakcie treningu dryfowała w stronę `brake ≈ 0.88`, wszystkie wartości `brake ∈ [0.25, 1.0]` dawały identyczny fizyczny stan (bezruch), więc `∇_a Q(s, a) ≈ 0` i agent nie potrafił sam zejść z hamulca.
- **Rozwiązanie częściowe (commit `5cfe7fd`):** dodanie gładkiej kary `standstill_brake_penalty = -0.05 * requested_brake` dla bezruchu poza luką.
- **Obserwacja 2 (odkrycie luki w adapterze — run `20261211-071353`, krok `200k`):** gdy podwyższono entropię i pojawiły się kolizje `-100`, agent znalazł precyzyjną lukę w regułach adaptera: na starcie generował akcję **`[-0.12, 0.14, -0.43]`**:
  - `signed_throttle = -0.12` (znak przeciwny do kierunku `FORWARD` → `executed_throttle = 0.0`, ale `|-0.12| < direction_switch_threshold = 0.15` → brak przełączenia na wsteczny),
  - `brake = 0.14 < brake_deadzone = 0.25` → brak hamowania i prawie zerowa kara `idle_brake` (`-0.007`/krok).
  - Krytyk oceniał takie „stanie w martwej strefie” (`Q = -29.03`) wyżej niż ruszenie do przodu (`Q = -29.12`).
- **Rozwiązanie pełne (commit `921a07e`):** dołożenie stałej kary za sam bezruch poza obszarem luki (`standstill_penalty = 0.03` gdy `speed < 0.1 m/s` i `not inside_goal`), zachowując jednocześnie gładki składnik `-0.05 * requested_brake` (i zerując karę całkowicie wewnątrz luki, aby nie przeszkadzała w fazie `hold`).

---

## 3. Inżynieria funkcji nagrody — napotkane patologie i poprawki

To jeden z najbogatszych empirycznie wątków projektu — każdy z poniższych błędów wystąpił realnie w CARLA, został zdiagnozowany ilościowo i zabezpieczony testem jednostkowym w `tests/test_parking_env.py`.

### 3.1. Ujemny potencjał PBRS → reward hacking przez kolizję i bezruch
- **Błąd (przed commitem `ed6f9e7`):** potencjał `_potential() = -(dist + 0.5 * yaw)` był ujemny, a dla stanu terminalnego przyjmował `0`.
- **Skutek:** natychmiastowa kolizja daleko od luki dawała shaping `0 - (-150) = +150`, co po dodaniu kary `-100` skutkowało **dodatnią nagrodą `+50` do `+80` za szybkie rozbicie samochodu**. Z kolei samo stanie w miejscu akumulowało niezdyskontowany zwrot rzędu `+547`.
- **Naprawa (`ed6f9e7`):** ograniczony, nieujemny potencjał `Phi(s) >= 0` (`parking_potential`), z maksimum w wyrównanym środku luki oraz testem jednostkowym gwarantującym, że przetrwanie daleko od luki jest zawsze wyraźnie lepsze od kolizji (`far_idle_disc > crash_disc + 30`).

### 3.2. Teleskopowe znoszenie czystego PBRS przed pierwszym sukcesem
- **Obserwacja:** zanim agent odkrył choć raz nagrodę końcową `+100`, samo kształtowanie potencjałowe PBRS + stały koszt czasu zbiegało u krytyka do `V(s) ≈ -3.03 - Phi(s)` (`critic_loss = 0.005`), przez co `gamma * Phi(s')` w równaniu Bellmana znosiło się do zera i zanikał gradient prowadzący w stronę luki.
- **Naprawa (`5cfe7fd`):** dodanie ograniczonej, niedodatniej kary krokowej za pozę (`pose_penalty <= 0`), wykalibrowanej tak, by zbliżanie się do luki było ściśle bardziej opłacalne od bezruchu jeszcze przed pierwszym sukcesem, a jednocześnie nie tworzyło zachęty do samobójczej kolizji.

### 3.3. Trzy kolejne lokalne minima geometrii wjazdu
1. **Wjazd nosem w krawężnik pod kątem ~50°:** przy słabej wadze kąta i dystansie liczonym do środka pojazdu agent preferował szybkie wbicie się przodem w lukę pod ostrym kątem.
2. **„Ściana kary za kąt” przed luką (`pose_yaw_scale_m = 6.0 m`):** zbyt szerokie aktywowanie kary za odchylenie kątowe karało pojazd już na pasie ruchu podczas samego skrętu w prawo w kierunku zatoki.
3. **Zatrzymywanie się okrakiem na białej linii (`box_overshoot_distance` jako średnia):**
   - Na 4 zrzutach z modelu `150k` (`sac-diag-goal-20261210-133302`) pojazd wjeżdżał czysto bez kolizji i zatrzymywał się za poprzedzającym autem, ale z lewymi kołami ok. `0.5–0.7 m` na lewo od białej linii (`x = 187.0`).
   - Przyczyną okazało się uśrednianie błędu po wszystkich 8 wierzchołkach bounding boxa: 4 prawe narożniki były już w luce (`overshoot = 0`), więc średnia zaniżała błąd wystającej lewej strony o połowę (`0.25 m` zamiast `0.50 m`), oddając już **95% maksymalnego potencjału** (`23.9 / 25.0`) przy minimalnej karze `pose = -0.012`/krok. Dodatkowo brama kąta `1.5 m` nadal karała skręt przy `d = 0.5 m`.
- **Ostateczna naprawa (commit `921a07e`):**
  - zmiana `box_overshoot_distance` ze średniej na **`max` (najbardziej wystający narożnik)** — bezpośrednio zgodne z warunkiem sukcesu `all(inside)`,
  - wyostrzenie skali blisko celu (`pose_distance_scale_m: 4.0 → 1.5`, `potential_near_scale_m: 2.0 → 1.5`), co zwiększyło gradient na ostatnich `60 cm` ponad 5-krotnie,
  - zawężenie bramy kary za kąt do `pose_yaw_scale_m = 0.4 m` (skręt podczas wjazdu w lukę ma zerową karę za kąt; wyrównanie jest wymuszane dopiero wewnątrz/tuż przy pełnym obrysie luki),
  - wprowadzenie nagrody pomocniczej **`hold_step_reward = +0.5`/krok** za każdą `0.1 s` utrzymania pojazdu w warunkach sukcesu przed pełnym zaliczeniem (`+100`).

---

## 4. Analiza geometrii luki i dobór tolerancji curriculum

- Pas parkingowy `ParkingSpace` w `Town05_Opt` ma szerokość **`3.00 m`** (`x ∈ [184.0, 187.0]`, gdzie `184.0` to krawężnik, a `187.0` biała linia).
- Pojazd ego (`vehicle.tesla.model3`) ma obrys ok. **`4.80 m × 2.16 m`**.
- **Ważne ograniczenie geometryczne:** przy docelowym marginesie wewnętrznym `parking_margin_m = 0.15 m` dopuszczalna szerokość prostokąta spada do **`2.70 m`**:
  - przy błędzie kąta `5°` szerokość rzutu Tesli rośnie do `2.57 m`, co zostawia zaledwie **`±6.5 cm`** luzu bocznego,
  - powyżej kąta **`6.6°`** pojazd **geometrycznie nie mieści się** w pasie `2.70 m` nawet w jego idealnym środku.
- **Wniosek dla curriculum:** początkowe progi (`0.15 m`, `5°`, `1.0 s`) były zbyt ciasne do odkrycia pierwszego sukcesu z losowej eksploracji. Poluzowanie etapu startowego (Stage 0 / D1) do `--parking-margin 0.0`, `--success-angle 10°`, `--success-hold 0.5 s` zachowuje pełne fizyczne zmieszczenie wszystkich 8 narożników w zatoce `3.00 m` bez kolizji, zwiększając jednocześnie boczny margines błędu do `±21–42 cm` i odblokowując pierwsze sukcesy.

---

## 5. Architektura sieci, hiperparametry SAC i stabilność uczenia

### 5.1. Zastąpienie płaskiego MLP dwugałęziowym ekstraktorem CNN + MLP
- **Problem:** początkowy płaski ekstraktor (`Linear(312, 256)`) łączył 288 komórek LiDAR (w większości wartości `1.0`) z 20–24 liczbami telemetrii, stanu adaptera i (w trybie diagnostycznym) celu, przez co kompaktowe sygnały sterujące były tłumione.
- **Rozwiązanie (commit `5cfe7fd`, `models/features.py`):**
  - gałąź LiDAR: 3-warstwowa cykliczna sieć 1D CNN (`circular` padding na 72 sektorach kątowych, 4 kanały pasm wysokości) → `64` cechy z `LayerNorm`,
  - gałąź wektorowa: osobny MLP z `LayerNorm` na czujnikach parkowania, telemetrii, ostatniej akcji i stanie adaptera → `64` cechy,
  - fuzja do `128` cech (`~47.4k` parametrów ekstraktora, `~642k` parametrów łącznie z aktorem i dwoma krytykami `256×256`).

### 5.2. Eksplozja Q-value przy `gamma = 0.9967` oraz rola `target_entropy`
- **Obserwacja (run `20261211-090830`, krok `175k`):** podczas wznawiania krytyka `150k` na zaostrzonej skali nagrody (`-42 → -72`/epizod) z `shaping_gamma = 0.9967` (horyzont `303` kroków) oraz `SAC_TARGET_ENTROPY = -1.0`:
  - `critic_loss` eksplodował z `0.95 → 20.0 → 49.7`,
  - krytyk zaczął przewidywać **`Q = +63` do `+71`**, mimo że maksymalna nagroda w całym buforze wynosiła **`+0.035`** (klasyczna rozbieżność bootstrapu / *deadly triad*),
  - równolegle `target_entropy = -1.0` (zbyt wysokie dla przestrzeni 3D) podbijało `ent_coef` do `0.035`, rozdmuchując szum polityki do `std = [0.55, 0.65, 0.65]`.
- **Naprawa (commit `921a07e`):**
  - obniżenie dyskonta do standardowego dla SAC **`shaping_gamma = 0.99`** (horyzont `100` kroków = `10 s`),
  - ustawienie standardowego **`SAC_TARGET_ENTROPY = -3.0`** (`-dim(A)`),
  - start od czystych wag przy zmianie definicji nagrody (bez przenoszenia starego krytyka).
- **Efekt:** natychmiastowa, pełna stabilność krytyka (`critic_loss ≈ 0.05–0.48`, `Q ∈ [-45, +95]`) oraz powtarzalne uczenie aż do ponad `80%` sukcesów (diagnostyka) i `65%` w ewaluacji deterministycznej (same sensory).

### 5.3. Zasady bezpiecznego wznawiania treningu (`--resume`)
- Wznowienie na pustym buforze z `--gradient-steps 2` powodowało katastrofalne zapominanie krytyka w ciągu pierwszych 20 epizodów oraz spadek przepustowości z `~11 fps` do `4.1–7 fps`.
- **Wypracowany protokół:**
  - przy identycznej funkcji nagrody i geometrii: zawsze `--resume` razem z `--replay-buffer` oraz `--gradient-steps 1`,
  - przy zmianie geometrii/curriculum (np. zwężenie luki) bez starego bufora: automatyczny **`warmup_replay_buffer`** (`--resume-warmup-steps 3000`, commit `921a07e`), który zbiera `3000` świeżych przejść załadowaną polityką przed wykonaniem pierwszej aktualizacji gradientu.

---

## 6. Zmierzone wyniki eksperymentalne (stan na 13.12.2026)

Wspólne parametry etapu startowego (Stage C / D1): `--gap-extra 8` (luka ~12.7 m), `--approach-min 3 --approach-max 10`, `--parking-margin 0.0`, `--success-angle 10`, `--success-hold 0.5`, `--episode-seconds 30`, `seed = 42`, `gamma = 0.99`, `target_entropy = -3.0`.

### 6.1. Etap C — wariant diagnostyczny (`--diagnostic-goal-obs`, z relatywną pozą celu)
- **Przebieg:** `0 → 100k` (`100631`) → `185k` (`134924`) → `255k` (`sac-diag-goal-20261211-165634-seed42`).
- **Dynamika uczenia (wyraźny „efekt kuli śnieżnej” SAC po pierwszych sukcesach):**
  - `0–100k`: `0` sukcesów, ale dystans `< 2 m` od środka luki wzrósł z `1.0%` (`50k`) do `18.6%` (`80–100k`).
  - `126k`: pierwszy pełny sukces (`+25.6` w `29.0 s`), następnie `+80.7` (`6.3 s`) i `+84.2` (`3.9 s`).
  - `185k`: łącznie `24` sukcesy, `mean_r = -64.2`.
  - `255k` (`sac-diag-goal-20261211-165634-seed42`, 599 epizodów w tej sesji, 394 sukcesy):
    - ostatnie 100 epizodów treningu: **`79.0%` sukcesów**, **`4.0%` kolizji**, `mean_r = +47.6`, średni czas **`9.5 s`**,
    - ostatnie 59 epizodów treningu: **`81.4%` sukcesów (`48/59`)**, **`5.1%` kolizji**, `mean_r = +52.3`, średni czas **`8.2 s`**.

### 6.2. Etap D1 — wariant czysto sensorowy (BEZ `--diagnostic-goal-obs`, wyłącznie LiDAR `4×72` + 8 czujników + telemetria)
- **Przebieg:** `0 → 200k` (`sac-20261212-125734`) → `300k` (`sac-20261212-213617`) → `350k` (`sac-20261213-113127`).
- **Bogactwo sygnału sensorowego (pomiar z bufora):** pasmo 0 LiDAR (`0.08–0.30 m`, krawężnik/koła) aktywne w `48.3%` komórek, pasma 1–3 (`0.30–2.50 m`, nadwozia aut) w `20–23%` komórek; 8 czujników parkowania aktywnych w `13–37%` kroków na głównych kierunkach.
- **Dynamika uczenia w treningu:**
  - `0–200k`: pierwsze 8 czysto sensorowych sukcesów (od ok. `95–100k`, do `+82.8`), kolizje spadły do `3.0%` w ostatnich 100 epizodach; krytyk przeszedł na dodatnie `Q` (`max = +8.84` przy `175k`).
  - `200–300k`: `89` sukcesów w 428 epizodach; ostatnie 50 epizodów: **`56.0%` sukcesów**, **`0.0%` kolizji (`0/50`)**, `mean_r = +8.8`.
  - `300–350k`: `138` sukcesów w 300 epizodach; ostatnie 100 epizodów: `49.0%` sukcesów, `8.0%` kolizji, `mean_r = -9.3` (lekkie plateau w treningu przy szumie eksploracyjnym `std ≈ 0.55`, `Q ∈ [-32.9, +84.5]`).
- **Zamrożona ewaluacja deterministyczna modelu `350k` (`parking-evaluate`, 20 nowych seedów `1_000_000..1_000_019`):**
  - **Skuteczność:** **`13 / 20` sukcesów (`65.0%`)**, wszystkie udane próby w czasie **`3.6–5.1 s`** (`36–51` kroków), zwrot **`+81.7` do `+85.4`**.
  - **Bezpieczeństwo:** **`0 / 20` kolizji (`0.0%`)**.
  - **Niepowodzenia (`7 / 20`, same timeouty):** 3 epizody z pełnym bezruchem na starcie (`return ≈ -108.7..-110.8`) oraz 4 epizody z niepełnym/krzywym ustawieniem (`-84.8..-96.3`).
- **Porównanie diagnostyka vs same sensory:** usunięcie współrzędnych celu opóźniło wystrzał skuteczności o ok. `100–120k` kroków (co odpowiada kosztowi nauczenia się percepcji luki bezpośrednio z siatki LiDAR), ale **ta sama funkcja nagrody i architektura zadziałały bez żadnych zmian**.

---

## 7. Obserwacje jakościowe, ograniczenia i zjawiska badawcze (do sekcji *Dyskusja*)

### 7.1. *Shortcut learning* na geometrii tła — zależność LiDAR-u od muru (`MapLayer.Walls`)
- **Data obserwacji:** 13.12.2026.
- **Zjawisko:** cały trening sensorowy `0–350k` przebiegał na `Town05_Opt` z załadowaną warstwą `Walls`/`Buildings`/`Props` (`git.dirty = True` w `run.json`), gdzie za chodnikiem (ok. `3–5 m` za krawężnikiem, wysokość ~`2 m`, czyli dokładnie w pasmach 0–3 LiDAR-u) stoi ciągły ceglany mur.
- **Test ablacyjny (niezamierzony, ale bardzo wartościowy):** po wyłączeniu warstwy `Walls` w `map.py` ten sam model `350k`, który wcześniej parkował w 65% prób z 0% kolizji, wjechał w lukę, nie odebrał oczekiwanego echa muru po prawej stronie i **pojechał prosto daleko na trawę parku**.
- **Wniosek badawczy:** sieć LiDAR-owa nauczyła się używać stałego tła za chodnikiem (muru) jako pomocniczego punktu odniesienia głębokości wjazdu. Dowodzi to konieczności zachowania pełnej spójności warstw mapy między treningiem a ewaluacją oraz wskazuje na potencjalną metodę poprawy generalizacji (np. randomizacja tła / ograniczenie zasięgu lub pasm LiDAR / jawna kara za przekroczenie krawężnika).

### 7.2. Deterministyczny punkt stały (*fixed-point deadlock*) na statycznym spawnie
- **Data obserwacji:** 13.12.2026.
- **Zjawisko:** w ewaluacji deterministycznej modelu `350k` 3 na 20 epizodów (`#5, #14, #19`) zakończyły się brakiem jakiegokolwiek ruchu ze startu (`return ≈ -109`). Analiza 40 rzeczywistych stanów startowych z bufora wykazała, że w **7.5% (`3/40`)** przypadków deterministyczna akcja w kroku `0` miała `brake = 0.41–0.74 >= 0.25`.
- **Mechanizm:** w statycznym środowisku bez ruchu ulicznego zablokowanie ruchu w kroku `0` sprawia, że `obs_{t+1} == obs_t`. Polityka deterministyczna zwraca wtedy dokładnie tę samą akcję w pętli aż do timeoutu (300 kroków), podczas gdy w treningu stochastycznym losowy szum (`std ≈ 0.55`) po 1–3 krokach obniżał hamulec poniżej `0.25` i wyprowadzał auto z martwego punktu.

### 7.3. Brak fizycznej kolizji z krawężnikiem w CARLA
- **Data obserwacji:** 11.12.2026 (wizualizacja modelu `100k`).
- **Zjawisko:** najechanie kołem na niski krawężnik i wjazd na pas zieleni nie wyzwala `sensor.other.collision` w CARLA 1.0.
- **Obecne zachowanie i rekomendacja:** aktualny `max` `box_overshoot_distance` karze wystawanie poza `x_min = 184.0` i uniemożliwia zaliczenie sukcesu (wizualnie auto samo cofa z krawężnika), a celowo nie wprowadzono za to twardej kary `-100`, by nie wywołać paraliżującego strachu przed prawą stroną. W końcowej ewaluacji (Etap G/H) warto jednak raportować **częstość naruszenia krawężnika (`min(vertex.x) < 184.0`)** jako osobną metrykę jakości manewru.

### 7.4. Próba „doklejenia” Domain Randomization po 350k (dlaczego DR musi działać od kroku 0)
- **Data obserwacji:** 13–14.12.2026 (`runs/sac-20261213-131412` bez bufora oraz `runs/sac-20261213-144308` z buforem 100k).
- **Wariant bez bufora (`50k`, `350k → 400k`):** w ewaluacji deterministycznej `walls` spadło z `65%` na `10%` (`1/10`), a `open` dało `0/10` (`0%`) — gradienty z porażek na `open` rozjechały wyuczone filtry CNN.
- **Wariant z buforem 100k (`80k`, `350k → 430k`):** przez pierwsze `50k` nie było zapominania na `walls` (`26–30%` ogółem ≈ `55–60%` na `walls`) i wpadł 1 historyczny sukces na `open`, ale w końcówce (`ep 240–327`) polityka załamała się do `0/50` (`0%`), ponieważ wysokie `Q = +87` na `walls` wypchnęło `ent_coef` aż do **`0.07217`** (25× wyżej niż zdrowe `~0.003`), co rozbiło obie dystrybucje, gdy stare sukcesy zaczęły wypadać z bufora.
- **Korekta metodologiczna:** przełącznik `walls`/`open` zmienia jednocześnie 5 warstw mapy (`Buildings | Decals | Props | Particles | Walls`), więc obserwowane zjawisko dotyczy całej infrastruktury tła, a nie wyłącznie pojedynczego muru.
- **Rozwiązanie architektoniczne (14.12.2026):** pełny refaktor generatora i środowiska na lokalny układ współrzędnych dowolnej ulicy `ParkingLane(s, l)` + weryfikacja w żywej CARLA 1.0 **10 ulic** (`6` treningowych w `Town05_Opt` o zróżnicowanej gęstości odbić LiDAR `0.17–0.58`, `1` walidacyjna `town05_north_westbound` wyłączona z treningu, oraz `3` dedykowane pasy parkingowe na `Town03_Opt` do testu *zero-shot*) + jitter zaparkowanych aut i startu ego + trening od kroku `0` z `--background random`.

---

## 8. Dziennik kolejnych obserwacji (szablon do dopisywania)

| Data | Etap / Run | Obserwacja / Eksperyment | Wniosek / Akcja |
| :--- | :--- | :--- | :--- |
| 2026-12-11 | Etap C (`165634`, `255k`) | `81.4%` sukcesów / `5.1%` kolizji w treningu z `--diagnostic-goal-obs` | Potwierdzona funkcja nagrody i hiperparametry (`gamma=0.99`, `target_entropy=-3.0`) |
| 2026-12-13 | Etap D1 (`113127`, `350k`) | Ewaluacja 20 ep. (same sensory, `walls`): `13/20` (`65%`), `0` kolizji, `3.6–5.1 s` | Pierwszy w pełni sensorowy agent parkujący równolegle; wykryto *shortcut learning* na infrastrukturze tła i 7.5% deadlock na spawnie |
| 2026-12-13 | DR po 350k (`131412`, `144308`) | Próba doklejenia `--background random` do modelu `350k`: bez bufora `walls 65%→10%`, z buforem załamanie przy `ent_coef=0.072` | Domain Randomization musi działać od kroku `0`, zanim CNN utrwali skrót na jednym tle |
| 2026-12-14 | Refaktor wielouliczny | Sonda `world.cast_ray()` wykryła załamanie ok. `1.5°` na `east_main` i `west_overpass`; rozdzielono je na proste połowy (`8` płaskich ulic `town05_train` + `1` `town05_val` + `3` `town03_test`), dopasowano `width_m` do OpenDRIVE (`3.5 m` na pasach `Shoulder`/`Driving`, `3.0 m` w `downtown`) i dodano logowanie `lane`/`background`/`scenario_seed` do `monitor.csv` | Czysta geometria (`bay_dz=0.000 m`), bezpieczny domyślny podział trening/walidacja i pełna reprodukowalność |
| 2026-12-14 | Etap D2 (`102249` → `140526` → `170153`, `0→300k`) | Trening od zera (8 ulic × 8 kombinacji tła + jitter): monotoniczny wzrost skuteczności (`0%→14%→35%→48%` w ost. 100 ep., śr. czas `3.67 s`), brak *shortcut learning* na murach; ewaluacja deterministyczna (`approach 7–10 m`, 16 ep.): **`15/16` (`93.75%`) sukcesów, `0/16` (`0%`) kolizji, `mean_return = +76.21`** | Odkryto przyczynę deadlocków na starcie (`approach 3–4 m` spawnował ego już równolegle obok pustej luki `right=1.0`); kolejny etap: wydłużenie dojazdu (`7–15 m`) i zwężanie luki (`gap_extra 8→5→3→2 m`) |
