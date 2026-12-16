# NeuronBox v2 runs

**Terms used below:**
- **"The box":** everything NeuronBox v2 adds to Easy Herbivore. That is the
  36 sine neurons L1N1–L3N12 (3 layers of 12) and their 1,224 synapses, all
  starting at weight 0. It excludes Easy Herbivore's own 15 synapses and its
  Hidden0/Hidden1.
- **"Box push":** the input an output neuron currently receives from L3,
  i.e. Σ weight × L3 neuron value.

## Planned: carnivore phase (on the roadmap, not cancelled)

`NeuronBox_v2_Carnivore.bb8template` (built with `make_neuronbox.py --carnivore`)
was checked in-game on 2026-10-22: brain intact, eats meat.

Steve's plan, once the herbivores have reached a reasonable point:
1. Pause the herbivore run.
2. Create a mirrored world for the carnivores whose zones spawn meat
   instead of plants.
3. Let them evolve there while slowly lowering the meat zones' fertility
   and raising the spawn rate of random virgin bibites.
4. Goal: real predators, later co-evolving with the herbivores.

**GreenBibite → Want2Eat.** In Easy Herbivore this is −0.843: a bibite eats
less when the nearest bibite is green. Steve calls it the devs' "green flag"
(literally) that evolution is working, and both runs' winners turned green
to exploit it. The 2025 carnivore flipped the sign but had +0.3829782, which
looks like a hand-editing slip (0.84 → 0.38). On 2026-10-31 the v2
carnivore was rebuilt with the exact mirror, +0.842978239.
Checked whether 0.383 was engineered against the output function. Want2Eat
is TanH with bias 1.228, so it outputs 0.842 with no green in view.
- At full green, 0.383 gives 0.923 and the mirror gives 0.969. Tanh
  saturates near 1, so the two behave almost alike.
- No transfer-function logic explains 0.383; the matching digit tail
  (…29782) points to a slip.

**2026-10-31 carnivore rebuild:**
- BibiteAngle → Rotate was flipped to +0.127 (turn toward bibites),
  matching every official hunting template.
- GreenBibite → Want2Eat stays at +0.843.
- Want2Attack and mouth size are left as is until we understand what those
  values do in-game.

**The game's own carnivore templates, for comparison (2026-10-31).**
Official templates Squalus nova, Vulture, Scorpion, Parasite and Seeker
shooter, plus Nigel in v0.5 format. Squalus nova is described as having
evolved to kill.

| | Squalus nova (shark) | Parasite | Seeker shooter | Nigel | Vulture (scavenger) | v2 carnivore |
|---|---|---|---|---|---|---|
| BibiteAngle → Rotate | **+11.3** | +2.5 | +0.77 (off) | +1.26 (concentration angle) | none (BibiteCloseness → Rotate −0.69) | −0.127 (inherited) |
| GreenBibite → Want2Eat | **+1.27** | — | — | — | — | +0.843 |
| Want2Attack inputs | bias +5, Tic −15 | BibiteCloseness +3.5, MeatCloseness +5.7, Fullness −5.8 | MeatCloseness +2.8, bias −2.8 | bibite concentration +2.7 | Speed +1.1, hidden +1 | none (bias 0 → constant 0.5) |
| Mouth muscles | 7.6 | 2.1 | 6.4 | — | 9.0 | 1.5 |

Every one that hunts steers toward bibites, and every carnivore wires
Want2Attack to something. Squalus, Vulture and Easy Herbivore all share the
Want2Eat bias of 1.228, which suggests a common dev-made base.

## Reference: sweeps in the 2025 NeuronBox 1 run

Steve: a lucky descendant line taking over from a rough starting species is
expected behavior, the system finding a lower energy state, and it keeps
happening for a long time. The 2025 run confirms it.

For each `Neuron_Box_Test_1_*` save on the A: drive, the most recent species
that every living herbivore descends from:

| Save | Sim h | Gen max | Common ancestor from gen | Generations back |
|---|---|---|---|---|
| 07-19 13:00 | 72 | 76 | 37 | ~39 |
| 07-20 | 131 | 137 | 89 | ~48 |
| 07-23 | 277 | 289 | 194 | ~95 |
| 07-26 15:00 | 359 | 357 | 285 | ~72 |
| 07-31 | 467 | 478 | 378 | ~100 |
| 08-08 | 630 | 638 | 538 | ~100 |
| 08-11 | 679 | 676 | 609 | ~67 |
| 09-07 (final) | 878 | 875 | 817 | ~58 |

- The whole population coalesced within ~40–100 generations at every point.
  Sweeps never stopped.
- Both runs make ~1 generation per sim-hour.
- v2 at 10-30 (gen 62: 97% from gen 36) is in line with 2025 at a similar
  stage (gen 41: 90% from gen 17).

**Ancestry depth over time (2026-11-01).** Measured at species
resolution from each save's species tree:
- **Whole population:** how many generations back everyone alive shares one
  ancestor species.
- **Pairwise:** the mean over random pairs of how far back each pair shares
  an ancestor.

| Run / save | Alive | Gen median | Whole population | Pairwise mean |
|---|---|---|---|---|
| 2025 07-19 | 308 | 71 | 34 | 19 |
| 2025 07-20 | 310 | 127 | 38 | 31 |
| 2025 07-23 | 537 | 283 | 89 | 54 |
| 2025 07-26 | 533 | 352 | 67 | 48 |
| 2025 07-31 | 1052 | 468 | 90 | 55 |
| 2025 08-08 | 1256 | 623 | 85 | 66 |
| 2025 08-11 | 1127 | 669 | 60 | 42 |
| 2025 08-24 | 1037 | 690 | 81 | 44 |
| 2025 09-07 | 1256 | 870 | 53 | 48 |
| v2 10-26 | 529 | 43 | 43 (seed) | 30 |
| v2 10-30 | 626 | 53 | 52 (seed) | 18 |
| v2 11-01 | 515 | 64 | 28 | 14 |

- In 2025, pairwise depth roughly doubled over the first ~300 generations
  (~20–30 → ~50), then held at ~42–66 for the rest of the run, while the
  population grew ~4×.
- Pairwise depth (~50 generations) is far below the census population
  (500–1,250). Pure neutral drift in a population that size would give a
  depth on the order of the population size, so takeovers are much faster
  than drift alone would produce. That is consistent with selection and/or
  very uneven reproduction.
- Sudden drops mark takeovers: 2025 08-08 → 08-11 (66 → 42) and v2
  10-30 → 11-01 (18 → 14).

**The agreed "adapted enough" (plateau) test (2026-11-01, restated 12-16).**
- **Data:** the game's own log (`data.bin`, read by `tools/game_log.py`),
  not save-to-save comparisons. Saves happen at irregular times.
- **Main metric:** the bibite share of total energy, averaged per doubling of
  time since the last settings change (`--since 29.0`). Gains that shrink
  from one doubling to the next mean it's approaching a ceiling. "Adapted
  enough" means the next doubling is predicted to add less than X%. X is a
  judgment call, not yet set.
- **Also watch** gene directionality (trending vs wandering), and since 11-19
  the plant / meat / free shares settling too.
- **Hidden build-up check:** the sensitivity inside L3 vs at the outputs. A
  settled population shows flat efficiency AND flat internal sensitivity.
  Rising internal sensitivity means structure may be accumulating ahead of
  a behavior change.
- **Brains are part of it (Steve, 12-16):** a plateau also means a local
  optimum in brain adaptation. The point is to know the steady state under
  the current settings ("what will happen if we leave the sim running for
  infinity more hours", "not transient effects"). That lets later changes be
  credited to the settings, and shows whether this is "an evolutionary cul
  de sac" where only a settings change will show more behavioral/brain
  adaptation.
- **Brain timeline:** `tools/brain_timeline.py <saves...> --since 29`
  computes the brain measures for every save at its sim time, and averages
  them per doubling window (cached in `brain_timeline.csv`).
- **Rejected:** a fixed window such as "flat across two takeover cycles". It
  presumes how long adaptation takes, which can't be known and should slow
  down over time. Takeovers aren't a criterion.

**"Adapted enough?" signals (2026-11-01).**

**The 2025 run was not fixed-settings.**
- Mutation settings changed several times: background variance, synapse
  vs neuron share, relativity.
- Meat decay was changed repeatedly.
- Carnivores were added at 07-26, and a plant zone ("Zone 1") at 07-27.
- So its population rise (~300 → ~1,250) is partly the added food, not
  only adaptation. It can't calibrate plateau timing cleanly.
- The one clean stretch is 07-20 → 07-26, with no settings changes:
  herbivores went 310 → 533 while standing plant energy fell 435 → 215 kE
  (1,405 → 405 E per herbivore), a real efficiency gain over gens ~127–352.

**v2, standing plant food in zones, with fixed settings since the hex swap:**

| Save | Sim h | Gen median | Alive | Plant energy on ground (kE) | Per bibite (E) |
|---|---|---|---|---|---|
| p4 | 29.0 | 34 | 485 | 1,145 | 2,360 |
| p10 | 40.9 | 40 | 432 | 775 | 1,795 |
| 10-26 | 44.8 | 43 | 529 | 640 | 1,210 |
| 10-28 | 54.0 | 46 | 572 | 680 | 1,185 |
| 10-30 | 64.4 | 53 | 626 | 485 | 775 |
| 11-01 | 77.6 | 64 | 515 | 455 | 885 |

Still trending down, so not plateaued.

**Correction (2026-11-01):** a pellet's `amount` is material, not energy.
Plant material holds 5 E per unit and meat 10 (world material settings), so
these tables now show energy, ×5 the earlier figures.
- The earlier claim that ungrazed pellets "hold only 20% of their size" was
  wrong: they are full size, and an ungrazed zone sits at its whole biomass
  cap.
- `run_stats.py`'s zone food % was numerically right all along and now uses
  the real conversion.

**The game's own log (`tools/game_log.py`, 2026-11-01).** Every save's
`data.bin` holds the game's statistics, logged every 60 sim-seconds from the
start of the world and downsampled with age. It's a regular series that
doesn't depend on when saves happen.

Bibite share of total energy, where the total is bibites + plants + meat +
free (unspawned) biomass:

| v2 sim h | 31 | 39 | 47 | 55 | 63 | 71 | 75 |
|---|---|---|---|---|---|---|---|
| bibite share | 28.1% | 28.5% | 31.5% | 34.1% | 35.3% | 32.4% | 31.7% |

| 2025 sim h | 168 | 216 | 288 | 336 | 432 | 528 | 624 | 720 | 816 | 864 |
|---|---|---|---|---|---|---|---|---|---|---|
| bibite share | 17.5% | 22.2% | 26.9% | 27.2% | 30.4% | 34.5% | 34.2% | 31.2% | 31.4% | 32.5% |

- The 2025 run rose to ~31–35% by ~430 h and then held there for the rest
  of the run, through its settings changes.
- 2025's 384 h point (88.8 ME total, 4,528 bibites) is the 07-26 mass
  carnivore spawn.
- **v2 per doubling of time since the hex swap** (mean share): 34.9–41.0 h
  29.0%, 41.0–53.2 h 30.3%, 53.2–77.6 h 32.6%. Gains per doubling are +1.3
  then +2.3 points, not shrinking, so still climbing.

**New readouts (2026-11-01).**

`game_log.py --since <h> --genes` gives the doubling table and per-gene
trends from the game's log.
The reader was verified against the in-game Stats panel on 2026-11-01.
Values and times match exactly at the 1h, 10h and 2-day views, for Biomass
and Entities Count. Point i of each resolution level sits (i+1) steps
before the save, as the game draws it.
The gene log was verified against the Gene Analysis panel the same day
(Jaw Muscles WAG at 1 h, 2 h, 4 h and 3d0h ago). Bin counts and
percentages match exactly, e.g. 158 of 551 (28.7%) at 1 h and 100 of 584
(17.1%) at 72 h. Times now follow the panel's rule, and only the points the
panel shows are kept. Decoded gene medians match the save's bibites
within histogram resolution: MouthMusclesWAG 8.18 vs 8.19, ViewRadius 194
vs 196. A gene at exactly 0 reads slightly above 0.

v2 since the hex swap (28.8 → 77.6 h), most-moved genes (net change as % of
the gene's range, directionality):

| Gene | Net change | Directionality |
|---|---|---|
| ColorB | −64% | 0.66 |
| MouthMusclesWAG | +55% | 0.95 |
| PheroSense | +44% | 1.00 |
| EyeOffset | −44% | 0.66 |
| LayTime | +34% | 0.95 |
| StomachWAG | +34% | 1.00 |
| ViewRadius | +23% | 0.97 |
| SizeRatio | −15% | 0.62 |
| SpeedRatio | 0% | 0.00 |

**Hidden vs expressed** (`run_stats.py` sweep), the strongest input per
bibite, median:

| Save | Own state: outputs / L3 | Surroundings: outputs / L3 |
|---|---|---|
| p4 | 0.0014 / 0.013 | 0.0005 / 0.0036 |
| 10-30 | 0.026 / 0.087 | 0.0039 / 0.013 |
| 11-01 | 0.028 / 0.098 | 0.0065 / 0.021 |

Outputs stay ~0.3× the L3 response in all three, so internal structure is
growing in step with expression. There is no sign yet of unused internal
state piling up.

**11-06 save (166.7 h, gen 122–139; +89 sim h since 11-01, ~0.75 sim h per
real hour).**

- **Population:** 960 alive, up from 515.
- **Energy:** bibite share per doubling since 29.0 h is 28.6 → 32.7 → 31.6
  → 35.1% (+4.0, −1.1, +3.5). Older windows rely on coarse log points.
  Still climbing.
- **Brains** (sweep, median per bibite):
  - Own state 0.106 at outputs (was 0.028); surroundings 0.021 (was
    0.0065); inside L3 0.28 / 0.053.
  - Input-dependent push: median 0.058, max 0.20; 600 of 960 are above 0.05.
  - Top surroundings inputs: Phero2Angle, Phero3Angle.
  - Wiring: every kind has a mean |w| of ~0.07–0.10. No latches; the
    largest self-loop is +0.46.
- **Bodies, since 29 h** (gene log, directionality in brackets):
  - SizeRatio 1.19 → 0.50 (0.84); HatchTime 21 → 71 (0.77).
  - Living bibites' HatchTime/BroodTime median is now 0.83, about double
    11-01's newborns, so babies are much bigger.
  - MouthMusclesWAG is back down to ~3.6 (from ~8.2 on 11-01).
  - HerdCohesionWeight 0.55 → 3.44 (0.92); HerdSeparationDistance 13 → 62.
  - BrainAverageMutation 8.2 → 1.8 (median 1.6; 187 bibites at 0).
- **Newborns:** median age at death is 2.4 min (was 1.7). The last hour had
  3,911 births with 960 alive, ~4 per bibite per hour (was ~7).
- **Want2Lay:** bias −0.86, output median 0.302; 38 of 960 are holding eggs.
- **Lineage:** everyone descends from 13203 *pizamampfus* (gen 57), and 50%
  from 15101 *lacerdus* (gen 110). The top species are now genus
  *Godopedrus*: 15796 *leo* (240) and 15742 *leventianus* (178).
- **Species tied to zones:** 1.09× (mixed).

**Brain timeline, first run (12-16; 29 saves from 29.0 to 394.6 h).**
- Gap: no saves between 77.6 h and 166.7 h, so the 74.7–120.4 h window has
  one save.
- **Own-state responses are still climbing, roughly linearly in sim time:**
  - push at the outputs 0.106 (166.7 h) → 0.254 (394.6 h);
  - inside L3 0.278 → 0.403;
  - real behavior change 0.058 → 0.087.
  - Per doubling, own_out gained +0.087 then +0.053. A smaller gain per
    doubling, but at a steady rate per sim hour, so not levelling off.
- **Surroundings rose until ~210–220 h, then fell back and has been flat:**
  - push at outputs peaked 0.035 (211.5 h), now 0.014–0.030;
  - inside L3 peaked 0.074, now 0.029–0.051;
  - real behavior change ~0.010–0.019, now 0.011.
  - Per doubling: sur_out −0.003, sur_L3 −0.016, beh_sur −0.004.
  - Shared habits from a surroundings input: 1–2 at 211–235 h, none since.
- **Shared habits:** 0–1 until 200 h, then 4–8. Largest size 0.006 → 0.032.
- **Feedback connections are not in use:** feedback / forward mean |w|
  went 1.06 at 29 h to ~0.90–0.93 since 54 h. Feedback weights sit slightly
  below forward drift.
- **Self-loops:** the largest sits at 0.43–0.83. There has never been a
  latch.

**12-16 save (394.6 h, gen 242–261; +6.6 sim h).**
- **Run speed, eighth pair:** 388:00:52 at 12-15 19:57:59 → 394:35:48 at
  12-16 06:45:57 is 6.58 sim h in 10.80 real h, **0.61 sim h per real
  hour**. The readout fell x0.84 → x0.45 as the population jumped.
- **Baby boom from ~390 h** (hourly data.bin):
  - births 3,200 → 5,900 per sim h, deaths following;
  - bibites + eggs 722 (388 h) → 1,068 (394 h); 955 alive;
  - mean eggs laid per bibite 3.1 → 3.8–4.3;
  - bibite energy flat (~920–970 kE), so energy per head fell 1.29 →
    0.87 kE;
  - median death age 2.6 → 1.9 min, median age alive 20 min, newborn size
    0.143 → 0.090, SizeRatio 0.53 → 0.44.
- **Behind it: 22688 *Rookuscamillae wüsteria*,** founded at 390 h (gen
  253, from *mestasgabrielus*), already 229 bibites. Its LayTime median is
  22 vs 35 for everyone else, so it makes eggs much faster. Its ClockSpeed
  is 4.1 vs 7.6. Its members are younger (15 vs 23 min) and smaller (0.42 vs
  0.81). A quantity-over-quality strategy (inferred).
  - Others: 22669 *glitchchooofi* (96, same parent), 22406 *Zhiluus
    harksus* (83), 22545 *blakethepattonius* (67).
- **Energy:** bibite share ~33–34% (low 31.9% at 392–393 h); meat ~18–20%,
  plants ~12%. Doubling gain +0.7 pts (12-12: +1.0).
- **Sweep:** own state 0.254 (highest yet), surroundings 0.022.
- **Shared habits:** eight, the most and strongest yet, all own-state.
  - TimeAlive: →Accelerate −0.032 (83%), →ClkReset −0.031 (87%), →Herding
    +0.022 (85%), →Want2Attack −0.019 (81%), →Want2Lay −0.013 (83%).
  - Speed: →Digestion −0.026 (89%), →Rotate −0.008 (80%).
  - Minute→Rotate −0.007 (81%).
- No latches; largest self-loop +0.68. Species tied to zones 1.23×.

**12-12 save (388.0 h, gen 240–256; +66.0 sim h).**
- **Run speed, seventh pair:** 321:57:20 at 12-08 10:43:33 → 388:00:29 at
  12-12 19:30:12 is 66.05 sim h in 104.78 real h, **0.63 sim h per real
  hour**. Steve: the game was "in background a bunch". Readout x0.53 →
  x0.81 as the population fell.
- **Doubling gains shrank for the first time:** the last window (208.5–388
  h) averages 35.4%, only +1.0 pt over the previous one (earlier gains were
  ±4).
- **But the share is falling now:** 38.1% at 364–370 h → 33.9% at 382–388
  h, the lowest since ~220 h. Meat 19.3%, plants up to 12.2% (from ~9.5% at
  358–364 h), free 34.6%.
- **Population falling:** bibites + eggs ~960 (320 h) → 748 (382–388 h);
  659 alive. Energy per bibite is about the same, ~1.25 kE (inferred from
  the biomass/count streams).
  - Deaths per bibite per hour went 3.3 (300–320 h) → 4.25 (380–400 h).
  - Median age at death 2.5 min; median age alive fell 35 → 25 min.
  - Eggs laid per bibite (mean) unchanged at ~3.
- **New genera.** Everything descends from 20126 *Ghostspectrae
  merkwuerdigus* (a daughter of *kularusvenertis*). Its descendants have
  drifted far enough to be named new genera:
  - *Rookuscamillae*: 22314 *micahberesi* (92), 22309 *mestasgabrielus*
    (68), 22354 *liatyschristinae* (47), and their parent 21700
    *millssilasius* (31);
  - *Rudolphaidenus*: 22145 *olssonrasmii* (48);
  - *Zhiluus*: 22397 *cortesgeramiaei* (38).
- **Bodies shifted:** HatchTime median 87 (12-07) → 65, the first big
  reversal of its long rise. SizeRatio 0.46 → 0.53. Newborn size 0.143.
  HerdSeparationDistance up to 78. Colour 0.67 / 0.59 / 0.35.
- **Sweep:** own state 0.240 (highest yet), surroundings 0.021.
- **Shared habits:** TimeAlive→Accelerate −0.021 (83%), back and three times
  stronger; Speed→Digestion −0.021 (81%); **TimeAlive→Want2Lay −0.009
  (81%)**, the first shared Want2Lay habit, with older bibites less willing
  to lay (own state, not food); Minute→Rotate −0.005 (81%).
- Meat in stomachs 4.7% of energy (highest so far); Diet median 0.001.
- No latches; largest self-loop +0.50 (12-07: +0.83, now gone). Species
  tied to zones 1.24×.

**12-07 save (322.0 h, gen 212–227; +23.5 sim h).**
- **Run speed, sixth pair:** 298:29:51 at 12-05 11:59:19 → 321:57:16 at
  12-07 08:04:33 is 23.46 sim h in 44.09 real h, **0.53 sim h per real
  hour**. The first screenshot is the 12-05 end one, so this assumes the
  game ran unpaused from it. Readout x0.57 → x0.52.
- **Energy:** the bibite share peaked at 39.0% (309–311 h), its highest
  yet, then fell to 36.1% by 321–322 h. Meat swung back up, 14.8% → 17.9%.
  Plants ~11%, free ~35%.
- **Population down:** bibites + eggs ~1,100 → ~940; 856 alive, the
  lowest since 11-20.
- **Meat explanation holds:** newborn size is back up 0.138 → 0.171 and
  SizeRatio 0.425 → 0.460 (12-01 → 12-07). Bigger babies, bigger corpses,
  more meat. Stomach meat share of energy 1.7% (12-01: 3.4%); Diet median
  0.015.
- **Species:** a radiation from 18795 *kularusvenertis*, which itself is
  down to 29. Its daughters: 20732 *quiekmevius* (113, founded 315 h),
  20271 *boycerianus* (106), 20559 *dukworthgregorius* (92), 20690
  *wiebegavinus* (53), 20769 *ducotephilippus* (25). The *mrmatheus* branch
  has dropped out of the top six.
- **Zones:** species tied to zones 1.35× (highest in weeks). *quiekmevius*
  holds 35% of East_Middle (big pellets) and 23% of East_North.
- **Sweep:** surroundings 0.030, own state 0.191 (highest yet).
- **Shared habits:** TimeAlive→EggProduction +0.031 (80%), the largest so
  far, is back; TimeAlive→Digestion +0.021 (84%); Speed→Grab −0.016 (81%),
  Speed→Digestion −0.010 (83%), Speed→Rotate −0.008 (85%); new
  TimeAlive→Rotate +0.006 (82%).
- No latches, but the largest self-loop is +0.83, the highest of the run
  (a latch needs >1.0).

**12-05 save (298.5 h, gen 203–217; +13.9 sim h since 12-01).**
- **Crash:** the game crashed earlier in the week and was resumed from the
  12-01 save, so whatever ran after 284.6 h was lost. The resume screenshot
  reads 284:54:20.
- **Run speed, fifth pair:** 284:54:20 at 12-04 09:21:48 → 298:29:51 at
  12-05 11:59:19 is 13.59 sim h in 26.63 real h, **0.51 sim h per real
  hour**, at ~1,075–1,170 bibites + eggs. The readout showed x0.59 / x0.57
  and 23–24 tps (vs 12–17 tps on 11-27 → 11-29 at a similar population).
  Pairs so far: 0.33, 0.33, 0.38, 0.43, 0.51.
- **Energy:** the bibite share is easing off its high, 38.4% at 279–281 h →
  36.7% at 297–298 h. Meat is flat at ~15%, plants ~10.5%, free ~37%.
  Bibites + eggs 1,169 → 1,080; 976 alive.
- **Species:** the *fuchi* branch is winning. 18795 *kularusvenertis*
  (155) and its daughters 19709 *pynnonenericus* (86), 20067 *hendriconis*
  (74, founded 288 h) and 20184 *alexius* (40) total ~355. The *mrmatheus*
  branch fell: 19379 *marinesandrewus* 260 → 74, plus daughter 20216
  *aggravatius* (34).
- **Sweep:** surroundings back up to 0.027 (12-01: 0.014), own state 0.171
  (highest yet).
- **Shared habits:** the four Speed habits, Speed→Want2Heal +0.012 (80%),
  →Grab −0.011 (87%), →Digestion −0.008 (85%), →Rotate −0.008 (87%). All
  the TimeAlive habits dropped out.
- No latches; largest self-loop +0.64. Species tied to zones 1.25×.

**12-01 save (284.6 h, gen 196–210; +19.6 sim h).**
- **Run speed, fourth pair:** 265:00:55 at 11-29 09:02:29 → 284:34:15 at
  12-01 06:36:09 is 19.56 sim h in 45.56 real h, **0.43 sim h per real
  hour**, at ~1,090–1,160 bibites + eggs (readout x0.55 → x0.47). Pairs so
  far: 0.33, 0.33, 0.38, 0.43.
- **Energy:** the bibite share stepped up to ~38% and has held there:
  37.5–38.7% in every 2 h step over 265–285 h. Meat ~15%, plants ~10%, free
  ~36%. The last doubling window (156.8–284.6 h) averages 36.7%, +4.7 pts
  over the previous one. Bibites + eggs ~1,100–1,160; 1,033 alive.
- **Species:** all one family. Ancestry runs bilolikargauravus → *devinni*
  → *mateuszjanuszes* → *karronzus*, then splits:
  - from *mrmatheus*: 19379 *marinesandrewus* (260, founded 264 h) and
    19283 *crombachius* (92);
  - from 18423 *fuchi*: 18795 *kularusvenertis* (169), and its own daughters
    19709 *pynnonenericus* (39) and 19741 *yodexxus* (33).
- **Sweep:** surroundings 0.014 (lowest yet), own state 0.163.
- **Shared habits:** TimeAlive→ClkReset −0.021 (85%); new
  TimeAlive→Accelerate −0.007 (83%), i.e. older bibites move slower;
  Speed→Grab −0.007 (80%), Speed→Rotate −0.007 (85%).
  TimeAlive→Digestion and Speed→Digestion dropped out.
- BrainAverageMutation median 4.03 (no real effect; see 11-24).
- **Why meat is falling** (asked 12-01; data.bin plus saves 11-08 → 12-01):
  - Meat energy 596 kE (200–220 h) → 438 kE (280–300 h), −27%. Deaths per
    hour rose slightly, 3,982 → 4,207. Meat pellet age is unchanged
    (median ~0.3 h), so meat lasts as long as before.
  - Each death leaves less meat: median meat pellet amount 8.9 (11-08) →
    5.9, and newborn body size (d2Size, under 2 min old) 0.183 → 0.138,
    tracking SizeRatio 0.53 (11-20) → 0.43. 78–83% of corpses are under 10
    min old. So smaller babies make smaller corpses (inferred).
  - Meat eating is small but up: meat is 3.4% of stomach energy (11-08:
    0.7%; 166 vs 36 units). Diet median is 0.000; at diet 0 meat digests at
    the world's minimum 15% (plants 50%). With meat's energy density 10 vs
    plant 5, a unit of meat is worth ~60% of a unit of plant.
  - Live bites are common but unchanged: 454 of 1,033 alive have been
    bitten (11-08: 419 of 945), from the template's constant half-strength
    Want2Attack. Not predation.
- No latches; largest self-loop +0.65. Species tied to zones 1.09×.

**11-29 save (265.0 h, gen 189–204; +8.8 sim h).**
- **Run speed, third pair:** 256:14:31 at 11-28 09:36:12 → 265:00:53 at
  11-29 08:52:25 is 8.77 sim h in 23.27 real h, **0.38 sim h per real
  hour**, at ~1,110–1,180 bibites + eggs (readout x0.43 at both ends).
  Pairs so far: 0.33, 0.33, 0.38.
- **Energy:** the bibite share is climbing again, 34.6% at 256 h → 37.0% at
  264–265 h, the highest of the run. Meat fell to 16.0%, plants ~10.5%,
  free 36.6%. Bibites + eggs eased 1,180 → 1,110 (982 alive).
- **Species:** 18757 *mudmanishus* (180) and 18795 *kularusvenertis* (93)
  both split from 18423 *Ghostspectrae fuchi* (235 h, from *karronzus*).
  *Corrected 12-01:* I first matched the wrong species. Two species are
  named *fuchi*, and the other one (17004 *Jihoonum fuchi*) is from
  *devinni*. So this is still the *karronzus* family, not a different
  branch. 18435 *mrmatheus*
  still leads (212); 18439 *grandpaeus* fell from 267 to 52.
- BrainAverageMutation median rose to 2.80 (11-28: 1.34). Per the 11-24
  correction this barely changes actual brain mutation.
- **Sweep:** surroundings 0.016 (flat vs 11-28), own state 0.166 (highest
  yet).
- **Shared habits:** TimeAlive→ClkReset −0.020 (89%), TimeAlive→Digestion
  +0.019 (86%), Speed→Digestion −0.009 (85%), Speed→Grab −0.008 (82%),
  Speed→Rotate −0.006 (85%). TimeAlive→EggProduction dropped out.
- No latches; largest self-loop +0.66. Species tied to zones 1.11×.

**11-28 save (256.2 h, gen 184–199; +7.2 sim h).**
- **Run speed, second pair:** 249:02:10 at 11-27 11:20:53 → 256:14:21 at
  11-28 09:21:11 is 7.20 sim h in 22.01 real h, **0.33 sim h per real
  hour** again, at ~1,200 bibites + eggs. The game's readout showed x0.37 /
  x0.33.
- **Energy is the flattest of the run:** hourly bibite share stayed within
  34.7–35.8% over 244–256 h. Meat 16.6–18.0%, plants ~10–11%, free ~37%.
  Bibites + eggs held at ~1,190–1,250. 1,054 alive in the save.
- **Species:** 18439 *grandpaeus* (267), 18435 *mrmatheus* (153), 18712
  *yurionicensis* (245 h, from karronzus ) (86).
- **Sweep, continuing a trend:** surroundings 0.016 (lowest yet; 0.034 on
  11-20), own state 0.153 (highest yet).
- **Shared habits:** TimeAlive→EggProduction +0.024 (83%), the largest
  habit so far; TimeAlive→ClkReset −0.012 (84%); Speed→Grab −0.009 (82%),
  Speed→Digestion −0.009 (87%), Speed→Rotate −0.006 (84%).
- No latches; largest self-loop +0.67. Species tied to zones 1.20×.

**11-27 save (249.0 h, gen 181–194; +8.8 sim h).**
- **Measured run speed (first screenshot pair):** 240:12:31 at 11-26 07:25:04
  → 249:02:10 at 11-27 10:30:50. That is 8.83 sim h in 27.10 real h,
  **0.33 sim h per real hour**.
  - The game's own sim/real readout went x0.51 → x0.29, and its tick rate
    20 → 12 tps, as bibites + eggs rose 1,053 → 1,284.
  - The ~0.75 used for the Dec 12 plateau date was measured at ~450–1,000
    bibites and is too high at this population.
- **Population is growing:** bibites + eggs 967 at 236 h → 1,284 at 249 h
  (1,158 alive in the save), the highest of the run.
- **Energy:** bibite share up to 35.1% (245–249 h), meat down to 16.9%,
  plants 10.4%, free 37.6%. The last doubling window averages 34.3%.
- **Species:** 17398 *karronzus* has been displaced by its daughters: 18439
  *grandpaeus* (324), 18435 *mrmatheus* (258) and 18508 *hofsteepascalus*
  (108, founded 238 h, also from 17398).
- **Sweep:** surroundings fell to 0.018 (lowest since 11-06); own state
  0.149.
- **Shared habits:** four. TimeAlive→Digestion +0.010 (82%) is back;
  Speed→Grab −0.009 (82%), Speed→Digestion −0.009 (83%), Speed→Rotate −0.006
  (81%). Speed→Want2Heal dropped out.
- No latches; largest self-loop +0.73. Species tied to zones 1.06×.

**11-26 save (240.2 h, gen 171–186; +5.3 sim h since 11-24).**
- Energy: bibites 33.5–33.8% over 229–240 h; meat 19.0%, plants 10.6%,
  free 37.0%. 981 alive. The last doubling window (134.6–240.2 h)
  averages 33.5% with sd 1.1.
- **Species:** 17398 *Ghostspectrae karronzus* still leads (218). Its
  daughter species are splitting off: 18439 *grandpaeus* (72) and 18435
  *mrmatheus* (47), both founded at 236 h. 18007 *radium* is no longer in
  the top three.
- **Sweep:** surroundings 0.025, own state 0.137.
- **Shared habits:** seven, but no longer any pheromone ones.
  - Speed: →Grab −0.013 (90%), →Want2Heal +0.013 (87%), →Rotate −0.007
    (91%), →Digestion −0.007 (82%), →ClkReset +0.006 (81%), →Want2Attack
    +0.006 (83%).
  - Maturity→ClkReset −0.010 (81%).
  - The Phero2Angle→EggProduction and Phero3Angle→Herding habits dropped
    out.
- No latches; largest self-loop +0.73. Species tied to zones 1.19×.

**11-24 save (234.9 h, gen 168–183; only +4.6 sim h since 11-21).**
- Energy: bibites 33.9% in 229–235 h (32–33% over 205–229 h); meat 18.8%,
  plants 10.6%, free 36.7%. 902 alive.
- **Correction: no lineage has frozen its brain.** In the game code
  (`NEATBrain.CopyBrain`) the number of brain mutations per birth is
  Poisson(BrainAverageMutation + Background Mutation Chance), and each
  mutation's size is BrainMutationSigma + Background Mutation Variance.
  - This world has chance 20 and variance 10%, so a bibite at 0 / 0 still
    gets ~20 mutations of size ~0.10 per birth. Raising its genes to 10 /
    0.011 only takes it to ~30 and ~0.11.
  - The 11-07 and 11-21 "brain mutation switched off" readings were wrong.
    Low values of these genes barely change how much brains mutate.
  - Both genes now drift with almost no effect on fitness (inferred).
- **Top species:** 17398 *Ghostspectrae karronzus* is down to 237 (from
  312). 18007 *Ghostspectrae radium* (founded 224 h, gen 168) has 110.
- **Sweep:** surroundings back up to 0.028 (11-21: 0.022); own state 0.139.
- **Shared habits:** Speed→Grab −0.015 (86%), Speed→Want2Heal +0.013 (87%),
  Speed→Rotate −0.008 (88%), Phero2Angle→EggProduction −0.005 (81%), and
  new Phero3Angle→Herding −0.004 (80%). TimeAlive→Digestion dropped out.
- No latches. Species tied to zones 1.13×.

**11-21 save (230.3 h, gen 161–181; +10.1 sim h).**
- Energy: bibites 32–33% through 205–229 h, 34.0% in the last partial hour;
  meat 20.6 → 18.8%. Plants 11%, free 36%. 915 alive.
- **17398 *Ghostspectrae karronzus*** (founded 205 h, gen 155) now holds
  312 of 915.
  - BrainAverageMutation median 0.91 and BrainMutationSigma 0.0002
    (others: 1.64 / 0.011). Population BrainAverageMutation median 1.42
    (140 at 0), down from 4.5 on 11-20.
  - *Corrected 11-24:* I first wrote that its brains were "nearly frozen".
    Wrong: background mutation (chance 20, variance 10%) is added on top of
    these genes, so every birth still gets ~21 brain mutations of size
    ~0.10 (see the 11-24 entry).
- **Sweep: surroundings fell to 0.022** (11-20: 0.034); own state rose to
  0.133.
- **Shared habits are strengthening:** Speed→Grab −0.018 (91%),
  Speed→Want2Heal +0.013 (87%), TimeAlive→Digestion +0.010 (83%),
  Phero2Angle→EggProduction −0.006 (84%), Speed→Rotate −0.006 (83%).
- Colour shifted toward red: ColorR ~0.93, ColorG ~0.5, ColorB ~0.03–0.06.
- Species tied to zones 1.07×. No latches.

**11-20 save (220.2 h, gen 156–171; +8.7 sim h).**
- **The slide may be bottoming out:** bibites 32.1% (205–213 h) → 33.2%
  (213–220 h); meat 21.7 → 20.1%. Plants ~11%, free ~35.5%. 802 alive.
- **A fast shift at ~184–196 h** (gene log), the same time the share
  slide and the birth surge began:
  - PheroSense radius 209 → 60.
  - HerdSeparationDistance 57 → 25 → ~15; HerdAlignmentWeight 2.6 → 1.5 →
    0.5 by 219 h.
  - Bibites went from wide pheromone sensing and loose, aligned flocks to
    short-range sensing and tight, unaligned clumps.
  - 17398 is now dominant (276 of 802).
- **Pheromones are spreading:** 363 / 191 / 169 bibites produce channels
  2 / 3 / 1; 2,871 spots (1,687 on 11-06).
- **Shared habits (≥80% same sign):** Speed→Grab −0.015 (85%),
  Speed→EggProduction +0.011 (83%), Speed→Want2Heal +0.011 (83%),
  Phero2Angle→EggProduction −0.005 (81%), TimeAlive→Digestion +0.004 (80%).
  - Caution: one species now holds 34% of the population, so some sharing
    may be common ancestry rather than independent selection.
- Surroundings sweep 0.034; own state 0.121. Brain mutation median 4.5.
  Species tied to zones 1.01×. No latches.

**11-19 save (211.5 h, gen 150–167).** Resumed from the 11-09 save after
the UPS failure. +11.5 sim h.
- **The bibite share is sliding** (timeline): 37.8% (149–157 h) → 36% →
  33.8% (189–197 h) → 31.8% (205–211 h). Population 1,070 → ~890.
- **Energy split** (share of the ~2.8–2.9 ME total), 154 h → 202 h:
  - bibites 37.0 → 33.6%
  - meat 17.5 → 19.3%
  - plants 12.4 → 11.3%
  - free (unspawned) 33.1 → 35.8%

  Over the whole run, standing plants fell from 21.5% (46 h) to ~11%.
- **Newborn mortality is worsening again since ~195 h.**
  - Births per 3 h rose from ~9.7k to ~12.3k, with population steady.
  - Median age at death fell from 2.9 to 2.2 min; q75 from 14.8 to 4.4 min.

  More babies die young, so more energy sits in bodies as meat. Inferred
  cause of the slide.
- **First shared habit driven by surroundings:** Phero3Angle → Herding
  −0.006 (81% same sign). Also Speed → Want2Heal +0.006 (80%).
  Surroundings sweep 0.035 (11-09: 0.028); own state 0.125.
- Brain mutation median 5.0 (18 at 0). Species tied to zones 1.20×. No
  latches. Top species: 17004 (141), 17398 (99), 17013 (77).

**11-09 save (200.0 h, gen 140–160; +9.5 sim h in ~19.5 real h).**
- **The energy share rose in a step, not a slope** (game log, ~8 h points):
  ~29% from 110–131 h (≈500 bibites), then a jump to 35–37% by 140–165 h
  (810–1,050 bibites), flat to ~190 h, and 32.6% at 197 h.
- **At the step (128 → 152 h), adults shrank and mouths shrank:**
  - SizeRatio 0.86 → 0.49; MouthMusclesWAG 5.7 → 2.9.
  - BroodTime dipped 91 → 70 and recovered to ~90.
  - The step coincides with the founding of 15101 *lacerdus* (129 h,
    gen 110), ancestor of 50% today (inferred link).
- **Since ~145 h the share has been flat, possibly drifting down**: a
  plateau candidate ~50 sim h / ~25 gens long. That's shorter than one
  takeover cycle, so too early to call.
- **Full timeline** (`game_log.py --since 29`, 8 h steps; bibite share):
  - 28% at 29–37 h, rising to 35% at 53–69 h.
  - Then a **decline** to ~29% over 85–133 h.
  - Then the step to 36–37% at 141–189 h, and 33.5% at 189–200 h.
  - So the share isn't monotonic: it rose, fell for ~60 sim h, and rose
    again. The early peak sits around the 12401/13203 takeover era (inferred).
- **Caveat on the doubling test:** windows that straddle a step mix
  pre-step and post-step levels, so they understate a plateau that follows
  a step.
- 833 alive. Brain mutation median 3.77 (41 at 0). Sweep: own state 0.113,
  surroundings 0.028. No shared habits; TimeAlive→EggProduction +0.016 (75%)
  is closest. Species tied to zones 1.36× (11-06: 1.09, 11-08: 1.21). No
  latches.

**11-08 save (190.5 h, gen 134–155; +13.8 sim h in ~28 real h).**
- 945 alive. Energy share per doubling: 29.2 → 33.9 → 30.3 → 35.4%. Still
  climbing, with the noisy middle dip.
- Sweep: own state 0.115, surroundings 0.024. No shared habit passes the
  80% / 0.005 bar now (age→heal dropped out). No latches.
- **BrainAverageMutation median rebounded to 3.23** (from 1.34). The low
  value was lineage-specific: 11-07's top species 15796 had collapsed brain
  mutation and now accounts for only 24% of the ancestry.
  - The new top species have higher brain mutation: 16558 *Godopedrus
    energemanus* (137, median 3.4), 16104 *Sachnovdanielis marcosreyesius*
    (102, 6.7) and 16097 *Lunaloutrae devinni* (98, 4.3).
  - New genus names appearing means lines are diverging.
  - Ancestry is unchanged: all from 13203, 50% from 15101.
- HatchTime 85 and still rising; LayTime 43. Species tied to zones 1.21×.

**11-07 save (176.7 h, gen 130–146; +10 sim h in ~20 real h).**
- 968 alive. Energy share in the last doubling window is 35.2%.
- Sweep: own state 0.115, surroundings 0.022 (11-06: 0.106 / 0.021).
- Shared habit TimeAlive→Want2Heal: +0.008 (84%). No latches.
- BrainAverageMutation median 1.34 (11-06: 1.58; 164 bibites at 0).
- HatchTime is still rising steadily: 75 now, directionality 1.00.

**What the strongest responses actually do (11-06).**

Method: sweep each key input over its typical range and compute each
output's *actual* value through its activation function, including Easy
Herbivore's own wiring and biases. Medians over 200 bibites.

- **Real behavior changes are small.** The largest is ~0.02 in output units,
  even though the pre-activation pushes are ~0.1.
  - Outputs mostly sit where their activation is flat: Want2Eat is tanh at
    ~0.84, and the pheromone outputs are ReLU, often at 0.
  - So my earlier "~0.1 push = visible behavior" rule of thumb overstated
    it.
- **Pheromone inputs:** changes of ≤0.004, and the direction is shared by
  only 50–64% of bibites, i.e. essentially random per bibite. There is no
  common pheromone-driven behavior yet.
- **The one consistent effect:** older bibites heal more. TimeAlive → Want2Heal
  is +0.013, in the same direction for 87% of bibites. TimeAlive → Grab is
  +0.013 (75%).
- **One curve shift, now handled by `run_stats.py`:** evolution raised
  Accelerate's bias from 1.13 to 1.88, which is near tanh saturation. The
  added layers' steady −0.25 pushes it back onto the steep part, so Easy
  Herbivore's own "brake near plants" reflex got stronger (−0.35 → −0.51
  across PlantCloseness 0→1).
  - This is a real behavior change, but not new sensing.
  - The behavior report credits the added layers only beyond a sweep with
    them frozen, so offsets like this aren't counted as sensing.
- **Pheromone production is rising regardless:** 295/196/70 of 960 bibites
  produce channels 2/3/1, and there are 1,687 spots in the world (504 on
  11-01). It doesn't depend on the inputs above, so it presumably comes from
  output biases or constant pushes (inferred).

**Newborn mortality (2026-11-01).**

From the game's log at 77.6 h, last hour:
- 3,453 births and 3,454 deaths, with ~515 alive.
- Age at death: q25 1.1 min, median 1.7 min, q75 3.6 min.
- The median age at death has risen from 0.5 min (48 h earlier) to 1.7 min.

So nearly every bibite dies within minutes of hatching.

Recently dead newborns (≤3.2 min) in the 10-28 / 10-30 / 11-01 saves:
- 779 of 786 died with zero energy (starvation). Only 5% had been attacked.
- Median age at death was 0.86 min.

Birth size decides it. The size at birth scales with HatchTime/BroodTime
(`BibiteGenes.RootOfMaturityAtBirth`). Newborns in the saves by that ratio:

| HatchTime/BroodTime | Newborns | Already dead | Median size |
|---|---|---|---|
| < 0.2 | 193 | 89% | 0.025 |
| 0.2–0.3 | 325 | 71% | 0.079 |
| 0.3–0.4 | 267 | 68% | 0.119 |
| 0.4–0.5 | 164 | 59% | 0.146 |
| ≥ 0.5 | 187 | 47% | 0.194 |

"Already dead" is a snapshot of bodies in the saves, not a survival rate,
but the gradient is clear.

Blind bibites (view angle < 20°) turned up 18 times across 21 saves, at
most 5 at once. All were ≤3.2 min old and none laid eggs: a recurring
mutation, not a lineage. With 84% of dead bodies being newborns, the data
can't show that blindness itself kills.

**Egg laying is near its decision threshold (2026-11-01).**

How laying works (`BibiteEggLayingOrgan`): EggProduction > 0.15 builds
eggs, and a finished egg is laid only while Want2Lay ≥ 0.25. Eggs are laid
behind the parent, and babies hatch where the egg lies.

In the templates Want2Lay is a sigmoid with bias 0, so 0.5: always lay.

At 11-01:
- The Want2Lay bias has drifted to a median of −0.81 (range −1.18 to +0.26).
- The output is a median 0.294 (range 0.227–0.548), just above the 0.25
  threshold. 15 of 515 bibites are currently below it, holding their eggs.
- The gap from the median to the threshold is ~0.22 in pre-activation
  units. Current input-dependent pushes are 0.02–0.07 (max).

Sitting near a threshold means small, food-dependent signals could switch
laying on and off, e.g. "lay where food is". Given 84% newborn starvation
(above), that would have a large payoff, and it is a candidate for the
first sensing-driven behavior.

**Watch:** the Want2Lay response to PlantCloseness/NPlants in the sweep, and
food density around eggs vs random spots.

**Input-dependent push in the 2025 run** (herbivores, same measurement as
`run_stats.py`; v1 has 2 added layers, so its input→output paths are 3
weights long, not 4):

| Save | Gen max | Median | p90 | Max | Above 0.1 |
|---|---|---|---|---|---|
| 07-20 | 137 | 0.053 | 0.094 | 0.15 | 20 of 310 |
| 07-26 | 357 | 0.166 | 0.250 | 0.44 | 462 of 533 |
| 08-08 | 638 | 0.303 | 0.463 | 0.69 | 1206 of 1256 |
| 09-07 | 875 | 0.313 | 0.503 | 0.79 | 1233 of 1256 |

In the final save's top 40 bibites, the push depends mostly on Speed, then
TimeAlive, Minute, Maturity, LifeRatio, Tic, EnergyRatio and Fullness.
External senses barely register (PlantCloseness ~0.1, against ~17 for Speed,
summed). So v1's added layers became controllers of internal state (speed,
age, time, energy), not processors of what the bibite sees.

**Sensitivity sweep (2026-10-30).** The input-dependent push compares
inputs at their saved values against zero, which underrates inputs that
happen to be 0 at save time. A fairer test: sweep each input over its
5th–95th percentile range in the population and measure the biggest change
at any output, from the added layers only.

| Input | Range in 2025 final | 2025 final (gen 875) median / p90 | v2 at 10-30 (gen 62) median / p90 |
|---|---|---|---|
| TimeAlive | 0.5–67 | 0.30 / 0.59 | 0.023 / 0.038 |
| Speed | 1–9.8 | 0.31 / 0.55 | 0.006 / 0.013 |
| Minute | 0–3.9 | 0.19 / 0.38 | 0.008 / 0.014 |
| Maturity | 0.1–4 | 0.11 / 0.19 | 0.010 / 0.020 |
| Fullness | 0–0.96 | 0.063 / 0.15 | 0.002 / 0.004 |
| PlantCloseness | 0–1 | 0.029 / 0.051 | 0.001 / 0.002 |
| NPlants | 0–0.25 | 0.025 / 0.040 | 0.001 / 0.002 |
| NBibites | 0–0.25 | 0.019 / 0.035 | — |
| PlantAngle | −0.09–0.07 | 0.009 / 0.015 | 0.001 / 0.002 |

- Even measured fairly, v1's external senses stayed ~10× weaker than its
  internal/time inputs after 875 generations.
- Part of the reason is the inputs' real ranges. TimeAlive and Speed span
  ~0–67 and ~1–10, while senses span ≤1. PlantAngle spans only ±0.09,
  because Easy Herbivore's own PlantAngle→Rotate reflex keeps the nearest
  plant nearly straight ahead.

## Test 2, hex phase (from 2026-10-25)

Settings changes and their sim times are in [settings_log.md](settings_log.md).

**The switch (sim time 28.8 h):**
- Food zones were hot-swapped to the 7-zone hexagon. Each zone is radius
  1/3 and only one of fertility, biomass or pellet size differs from the
  others, along one of the three lines through the Center.
- Totals were matched to the old world: 1.339 ME, 2.13 kE/s, ~6.7k pellets.
  All other settings are unchanged.
- Swapping deleted the old zones' pellets. Steve refilled by temporarily
  raising spawn rates and hand-spawning food, then cutting it back. That
  boomed the population from 546 to 731.
- `p4` (29.0 h) is the clean start of this phase.

`python tools/run_stats.py <save>` prints a per-zone table for this world.
Note: the world size setting (20 ku) is a radius.

**Correction (2026-10-26):** saves also contain bibites that have died but
not yet been removed (`body.dead`), about 30–40% of the saved bibites.
Before this fix, `run_stats.py` counted them as alive, so every population
count and per-zone count logged before 10-26 is too high. That includes the
pre-hex test 2 numbers below, e.g. "956 bibites" at 10-22 was 691 alive. The
table below is recomputed with living bibites only.

| Save | Sim h | Alive | Gen max | Species tied to zones | Brains vs own zone | Input-dependent push (median / max / count >0.01) |
|---|---|---|---|---|---|---|
| p4 | 29.0 | 485 | 38 | 1.35× | 0.979 | 0.0008 / 0.006 / 0 |
| p5 | 30.8 | 331 | 40 | 1.64× | 0.959 | 0.0011 / 0.011 / 1 |
| p6 | 32.4 | 320 | 43 | 1.63× | 0.971 | 0.0013 / 0.010 / 0 |
| p7 | 33.2 | 345 | 43 | 1.39× | 0.953 | 0.0017 / 0.012 / 1 |
| p8 | 36.0 | 344 | 44 | 1.31× | 0.967 | 0.0024 / 0.022 / 15 |
| p9 | 37.9 | 393 | 47 | 1.41× | 0.978 | 0.0028 / 0.022 / 36 |
| p10 | 40.9 | 432 | 50 | 1.61× | 0.954 | 0.0034 / 0.019 / 31 |
| 10-26 | 44.8 | 529 | 56 | 1.41× | 0.967 | 0.0048 / 0.040 / 62 |
| 10-27 | 48.3 | 575 | 59 | 1.69× | 0.935 | 0.0061 / 0.031 / 133 |
| 10-28 | 54.0 | 572 | 56 | 1.26× | 0.957 | 0.0086 / 0.070 / 247 |
| 10-30 | 64.4 | 626 | 62 | 1.26× | 0.970 | 0.0115 / 0.050 / 375 |
| 11-01 | 77.6 | 515 | 68 | 1.07× | 0.961 | 0.0187 / 0.068 / 473 |

Notes:
- p8→p9 ran overnight in the background at ~0.19 sim h per real hour
  (Windows throttling). In focus with throttling disabled, ~0.65–0.8.
- Input-dependent push is the steady trend: the median grew ~6× from p4 to
  10-26 (gen max 38→56).
- Species-zone tie and brain-zone numbers fluctuate between saves with no
  clear trend yet.
- Zone gene patterns flip between saves (e.g. East_Middle mouth muscles).
  At 10-26 the biggest mouths are in East_South (5.3) and West_South (5.1).
- 10-26 → 10-27 ran 3.5 sim h in ~11.4 real h (~0.31 sim h per real hour).
- **Two body plans at 10-27:**
  - Big mouth, fast and lean: species 12274 and its offshoot 12401 (created
    at 44.8 h). Mouth muscles ~7.7, speed ~1.6, size ~0.9, view ~190. Mostly
    on the west side (West_Middle, West_North, West_South).
  - Small mouth, bigger and slower: 12242. Mouth ~2.0, speed ~1.1, size
    ~1.2. Mostly in West_North, East_North and Center.
- Mouth muscles by zone are 7.5 in West_Middle (small pellets) against 2.8 in
  East_Middle (big pellets), even excluding 12401. East_Middle has few
  residents (39) and 84% of its food left.
- **10-28: the big-mouth line swept.**
  - 12401 has 181 of 572. 12242 (small mouth) is down to 1 bibite, and only
    55 bibites have mouth muscles below 4.
  - Mouth muscles are ~7 in every zone, and species-zone tie fell to 1.26×.
  - Run speed 10-27 → 10-28: 5.6 sim h in ~25 real h.
- **10-28: what the input-dependent push responds to.** For the top 5
  bibites, nearly all of it comes from TimeAlive and Maturity. Those inputs
  grow large (TimeAlive in minutes, up to ~85; Maturity up to ~13), so even
  tiny weights from them add up. These are age-dependent behaviors, not
  reactions to food or other bibites. Most common output carrying it:
  Herding (103 of the 247 bibites above 0.01), then Want2Eat (35) and
  PhereOut1 (34).
- **10-30: a single-ancestor sweep.**
  - 97% of living bibites (606 of 626) descend from species 12401
    *Printzilonum martinezfelixis*. It appeared at sim 44.8 h, generation 36,
    as an offshoot of 12274, the big-mouth line.
  - Tracing ancestry back from the current population: at 48 h one line was
    already the ancestor of 94%. The descendants have since split into 61
    species (equivalent to ~15 equally common ones).
  - 12401's founder versus its parent's species snapshot:
    - Diet 0.03 → 0, ClockSpeed 0.95 → 2.2, BroodTime 33 → 66,
      GrowthMaturityExponent 0.04 → 0.48, BrainMutationSigma 0.031 → 0.0003.
    - It also differs in 100 weights and 39 biases.
    - The snapshots are of single individuals, so this can't say which
      change mattered.
  - Since 10-28 standing food fell in every zone; East_Middle (big pellets)
    dropped from 92% to 43% as its residents rose 49 → 65. Median size went
    from ~0.95 to ~0.82.
  - Run speed 10-28 → 10-30: 10.4 sim h in ~53.5 real h.
- **11-01:**
  - Everyone descends from 12401. 99% descend from 12720 *textexae* (54.2 h,
    gen 46), and 59% from 13203 *pizamampfus* (69.0 h, gen 57), which is the
    top species (241 of 515).
  - Sensitivity sweep, median per bibite, own state vs surroundings:
    10-30: 0.026 vs 0.0039. 11-01: 0.0275 vs 0.0065. Surroundings grew ~1.7×
    while own state stayed flat. Two points only, so watch it.
  - Top surroundings inputs: Phero3Angle, MeatAngle, PlantCloseness.
  - Mouth muscles ~8 and size ~0.75 in every zone.
  - Run speed: 13.2 sim h in ~42 real h.

## Test 2 (started 2026-10-21, ~15 h at max speed)

World: the 2025 run settings saved as a scenario. That means zero brain costs,
weights and biases only (add/remove/toggle/type-change all 0), synapse/neuron
mutation split 0.6/0.4, background mutation chance 20 with variance 0.05, and
brainTPS 2. Seeded with a few NeuronBox_v2 copies. World saves:
`Savefiles/Neuron_Box_test_2_10-21-2026.zip` and `..._10-22-2026.zip`.

`ademinemesius_test2_2026-10-22.bb8` is the dominant species (11322) at the
10-22 save.

Population at the 10-22 save: 956 bibites in 38 species. Generations run 8–23
(median 18). Lifetimes are long; this bibite was ~2.5 sim-hours old.

- **The box is still dormant.** About 270 of the 1,224 box synapses are
  non-zero, but the largest is only ~0.1–0.19. The most any box path pushes
  into any output is 0.02 (median 0.005). An input reaches an output only by
  crossing four box weights in a row, so the signal is their product
  (e.g. 0.05⁴ ≈ 6e-6).
- **Real change so far is body and base network:**
  - Size and speed went up, view radius went up, and the clock slowed.
  - A few Easy Herbivore biases and weights moved slightly. For example,
    Minute→Hidden0 went from 5.79 to 6.07 and Accelerate's bias from 1.13 to 1.21.
  - The 5 disabled synapses all come from Easy Herbivore itself. No new
    toggles happened.
- **Mutation genes:**
  - BrainMutationSigma's median went from 0.0005 to 0.0048. 274 bibites
    (including this one) have it at 0, but brains still differ between them
    (all 536 members of species 11322 have distinct brains), so it isn't frozen.
  - BrainAverageMutation sits at 7–10.

**2026-10-22 ~06:40, settings change, run resumed:**
- Background Mutation Variance went from 5% to 10%.
- Mutation Value Relativity went from 50% to 25%.

Per the in-game tooltip, a lower relativity makes mutation size depend less
on a gene's current value, so genes stuck near 0 can climb back out. That
matters here: BrainMutationSigma had hit 0 in 274 bibites.

At x100 the game showed 20 tps and sim/real x0.51.

### 10-24 save (resumed from an autosave after a PC crash)

Numbers from `python tools/run_stats.py <save.zip>`:

- **Population:** 570 bibites in 59 species, down from 956 in 38.
  Generations 18–37 (median 32), so about 14 generations since 10-22.
- **Mutation genes:**
  - BrainMutationSigma median 0.0128 (was 0.0048). 185 bibites are at 0.
  - AverageMutationNumber median 1.49 (was 0.31).
- **Box weights:** median 442 non-zero box synapses (was 270). The largest
  box weight per bibite has a median of 0.30 (was 0.10) and a max of 0.54.
- **Box push on outputs:** median 0.032 (was 0.005), max 0.24. The max is a
  Want2Attack push in species 11690; Herding and Want2Lay also reach ~0.2.
- **But it's constant, not sensing.**
  - In the strongest case, L3N9's own bias (sin(−0.52) ≈ −0.49) times the
    −0.51 L3N9→Want2Attack weight adds a fixed +0.25. That offsets
    Want2Attack's bias, which has drifted to −0.415.
  - To find how much of the push comes from inputs, I re-ran one tick of the
    box with real inputs and again with inputs zeroed. The input-driven part
    is at most 0.006 (median 0.0005) across all 570.
  - So the box currently acts as extra output bias. The input→L1→L2→L3→output
    paths are still too weak to matter.

The 10-24 save file itself is gone, and the autosaves only keep the last 26.
Steve: almost no game time passed in it, so nothing real was lost.

### 10-25 save (~28.5 h game time; autosave every 10 min had stalled the overnight run, now disabled)

- **Population:** 533 bibites in 56 species, generations 20–38. That's only
  about one generation past 10-24.
- **Added layers:** median 449 non-zero synapses; the largest |weight| per
  bibite has a median of 0.30 and a max of 0.56. Basically unchanged from 10-24.
- **Push on outputs:** median 0.031, max 0.24 (−0.24 into Herding,
  species 11726).
  - The input-dependent part is at most 0.007 (median 0.0005).
  - `run_stats.py` now reports this split.
- **Diet:** trending to pure herbivore. Median 0.011, and 240 bibites are at
  exactly 0.

**Diversity at 10-25:**
- **Species:** 56 living, but most hold only a handful of bibites; it's
  equivalent to ~19 equally common species (inverse Simpson). All descend from
  the founder 11320, and splits that still have descendants are mostly from
  the last ~10 sim-hours.
- **Brains:**
  - Bibites in different species are about twice as far apart in weights as
    bibites in the same species (median distance 2.0 vs 1.1).
  - About 28% of the drift from the template is shared by the whole
    population; the rest happened after lines split.
  - Of the 1,260 added parameters, 864 vary noticeably between bibites (SD
    above 0.02). Only 2 have one value shared across the population.
- **Turnover is heavy:**
  - Of the 38 species alive on the 10-22 morning, only 3 have living
    descendants. One of them (11322) accounts for 74% of today's population.
  - Of the 55 alive on the 10-22 afternoon, 16 have living descendants, and
    one (11580) accounts for 64%.
  - This window included the boom-and-settle population drop, which kills
    lines on its own.
