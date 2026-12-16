"""Brain measures across every world save, placed at each save's sim time and
compared per doubling of time since the last settings change, the brain-side
counterpart of game_log.py's energy test.

The game's own log (data.bin) only records brain size, which never changes in
a weights-only world, so brain data exists only in saves. Saves are taken at
irregular times, so each one is placed at its own sim time and the doubling
windows average whatever saves fall inside them. Each save is a snapshot of
the population and can land mid-takeover; treat single rows as noisy.

Per save (same methods and 150-bibite sample as run_stats.py):
- own_out / sur_out: strongest own-state / surroundings input per bibite,
  push at the outputs from L3 (median over bibites);
- own_L3 / sur_L3: the same inside the last added layer (internal structure
  that may not reach behavior yet; the hidden build-up check);
- beh_own / beh_sur: strongest real behavior change owed to the added layers
  responding to an own-state / surroundings input (actual output value, added
  layers frozen as baseline), median over bibites;
- habits / sur_hab / hab_max: shared habits (same sign >= 80%, size >= 0.005),
  how many of them start from a surroundings input, and the largest one's size;
- loop_max / latches: largest sine self-loop weight and the number in the
  latch window (1 < w < 2.26);
- fb_ratio: mean |w| of feedback connections (L3->L1, L2->L1, L3->L2,
  outputs->L1) over mean |w| of forward ones (inputs->L1, L1->L2, L2->L3,
  L3->outputs); clearly above 1 = feedback in use beyond drift.

Results are cached in a CSV (default bibites/neuronbox_v2/runs/brain_timeline.csv)
keyed by file name and size, so only new saves are analysed on later runs.

Usage: python tools/brain_timeline.py <save.zip> [more saves...] [--since H] [--csv PATH]
"""

import argparse
import collections
import csv
import json
import random
import statistics as st
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_stats import (OWN_STATE, SWEEP_SAMPLE, LATCH_LO, LATCH_HI,  # noqa: E402
                       is_added, input_ranges, sweep_effects, behavior_effects)
from game_log import doubling_windows  # noqa: E402

FIELDS = ["file", "bytes", "sim_h", "alive", "gen_med",
          "own_out", "sur_out", "own_L3", "sur_L3", "beh_own", "beh_sur",
          "habits", "sur_hab", "hab_max", "loop_max", "latches", "fb_ratio"]
SHOWN = FIELDS[5:]


def wiring(bibites):
    forward, feedback, loops = [], [], []
    for b in bibites:
        nodes = {n["Index"]: n for n in b["brain"]["Nodes"]}
        for s in b["brain"]["Synapses"]:
            a, c = nodes[s["NodeIn"]], nodes[s["NodeOut"]]
            sa, sc = a["Desc"], c["Desc"]
            if not (is_added(sa) or is_added(sc)):
                continue
            w = abs(s["Weight"])
            if sa == sc:
                loops.append(s["Weight"])
            elif a["archetype"] == 0 or c["archetype"] == 1:
                forward.append(w)
            elif a["archetype"] == 1:
                feedback.append(w)
            elif int(sc[1]) == int(sa[1]) + 1:
                forward.append(w)
            else:
                feedback.append(w)
    return (max(loops), sum(LATCH_LO < w < LATCH_HI for w in loops),
            st.mean(feedback) / st.mean(forward))


def analyse(path):
    z = zipfile.ZipFile(path)
    sim_h = json.loads(z.read("scene.bb8scene").decode("utf-8-sig"))["simulatedTime"] / 3600
    bibites = [b for b in (json.loads(z.read(n).decode("utf-8-sig"))
                           for n in z.namelist() if n.startswith("bibites/"))
               if not b["body"]["dead"]]
    ranges = input_ranges(bibites)
    sample = random.Random(0).sample(bibites, min(SWEEP_SAMPLE, len(bibites)))
    best = collections.defaultdict(list)   # metric -> per-bibite values
    effects = collections.defaultdict(list)
    for b in sample:
        own_o = sur_o = own_h = sur_h = 0.0
        for inp, (out_e, hid_e, _) in sweep_effects(b, ranges).items():
            if inp in OWN_STATE:
                own_o, own_h = max(own_o, out_e), max(own_h, hid_e)
            else:
                sur_o, sur_h = max(sur_o, out_e), max(sur_h, hid_e)
        beh_o = beh_s = 0.0
        for key, (_total, from_added) in behavior_effects(b, ranges).items():
            effects[key].append(from_added)
            if key[0] in OWN_STATE:
                beh_o = max(beh_o, abs(from_added))
            else:
                beh_s = max(beh_s, abs(from_added))
        for k, v in [("own_out", own_o), ("sur_out", sur_o), ("own_L3", own_h),
                     ("sur_L3", sur_h), ("beh_own", beh_o), ("beh_sur", beh_s)]:
            best[k].append(v)
    shared = []
    for (inp, _o), ds in effects.items():
        same = max(sum(d > 0 for d in ds), sum(d < 0 for d in ds)) / len(ds)
        size = st.median(abs(d) for d in ds)
        if same >= 0.8 and size >= 0.005:
            shared.append((inp, abs(st.median(ds))))
    loop_max, latches, fb_ratio = wiring(bibites)
    row = {"file": Path(path).name, "bytes": Path(path).stat().st_size,
           "sim_h": round(sim_h, 2), "alive": len(bibites),
           "gen_med": st.median(b["genes"]["gen"] for b in bibites),
           "habits": len(shared), "sur_hab": sum(i not in OWN_STATE for i, _ in shared),
           "hab_max": round(max((m for _, m in shared), default=0.0), 4),
           "loop_max": round(loop_max, 3), "latches": latches,
           "fb_ratio": round(fb_ratio, 3)}
    for k, v in best.items():
        row[k] = round(st.median(v), 4)
    return row


def load_cache(path):
    if not path.exists():
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {(r["file"], int(r["bytes"])): r for r in csv.DictReader(f)}


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("saves", nargs="+")
    p.add_argument("--since", type=float, default=0.0,
                   help="sim hours when the world's settings last changed")
    p.add_argument("--csv", default="bibites/neuronbox_v2/runs/brain_timeline.csv",
                   help="cache / output CSV")
    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    out = Path(a.csv)
    cache = load_cache(out)
    rows = []
    for s in a.saves:
        key = (Path(s).name, Path(s).stat().st_size)
        if key in cache:
            rows.append(cache[key])
            continue
        print(f"analysing {Path(s).name} ...", file=sys.stderr, flush=True)
        rows.append({k: str(v) for k, v in analyse(s).items()})
        cache[key] = rows[-1]
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, FIELDS)
            w.writeheader()
            w.writerows(sorted(cache.values(), key=lambda r: float(r["sim_h"])))
    rows = sorted((r for r in rows if float(r["sim_h"]) >= a.since),
                  key=lambda r: float(r["sim_h"]))
    if not rows:
        print(f"no saves after {a.since:g} h")
        return

    print(f"brain measures per save since {a.since:g} h (see the docstring for definitions)")
    print(f"  {'sim h':>6} {'alive':>5} {'gen':>4} " + " ".join(f"{k:>8}" for k in SHOWN))
    for r in rows:
        print(f"  {float(r['sim_h']):6.1f} {r['alive']:>5} {float(r['gen_med']):4.0f} "
              + " ".join(f"{float(r[k]):8.4g}" for k in SHOWN))

    end_h = float(rows[-1]["sim_h"])
    print(f"\nper doubling of time since {a.since:g} h (mean of the saves in each window; "
          "shrinking changes = levelling off)")
    print(f"  {'window (sim h)':>17} {'saves':>5} " + " ".join(f"{k:>8}" for k in SHOWN))
    prev = None
    for lo, hi in reversed(doubling_windows(a.since, end_h)):
        # the newest window includes the last save itself
        inside = [r for r in rows if lo <= float(r["sim_h"]) < hi
                  or (hi == end_h and float(r["sim_h"]) == end_h)]
        if not inside:
            print(f"  {lo:7.1f} - {hi:7.1f} {0:5}   (no saves)")
            continue
        means = {k: st.mean(float(r[k]) for r in inside) for k in SHOWN}
        print(f"  {lo:7.1f} - {hi:7.1f} {len(inside):5} "
              + " ".join(f"{means[k]:8.4g}" for k in SHOWN))
        if prev is not None:
            print(f"  {'change':>17} {'':5} "
                  + " ".join(f"{means[k] - prev[k]:+8.3g}" for k in SHOWN))
        prev = means


if __name__ == "__main__":
    main()
