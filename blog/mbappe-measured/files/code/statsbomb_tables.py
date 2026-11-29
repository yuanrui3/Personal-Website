"""Build the comparison tables in the article from the output of statsbomb_extract.py.

Usage:  python statsbomb_tables.py [data_dir]
Needs:  pandas

Definitions
- Sprint-pace carry: straight-line carry distance / event duration >= 6 m/s, duration >= 1 s.
  This is ball displacement between events, not GPS speed.
- Shooting rows use open-play shots only (no penalties, direct free kicks or corners).
- "Under pressure", "one-on-one" and xG are StatsBomb's own tags and values.
"""
import pickle
import sys

import numpy as np
import pandas as pd

DATA = sys.argv[1] if len(sys.argv) > 1 else "statsbomb_data"
d = pickle.load(open(f"{DATA}/extracted.pkl", "rb"))
agg = pd.DataFrame(d["agg"]).fillna(0)
sh, ca, to, links = (pd.DataFrame(d[k]) for k in ("shots", "carries", "takeons", "links"))
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)

GROUPS = {
    ("Mbappe", "l1_2122"): "Mbappe PSG 2021-23", ("Mbappe", "l1_2223"): "Mbappe PSG 2021-23",
    ("Messi", "ll_1011"): "Messi Barcelona 2010-12", ("Messi", "ll_1112"): "Messi Barcelona 2010-12",
    ("Ronaldo", "ll_1516"): "Ronaldo Real Madrid 2015-16",
    ("Mbappe", "wc18"): "Mbappe World Cup 2018", ("Mbappe", "wc22"): "Mbappe World Cup 2022",
}
for k in ("ll_0910", "ll_1011", "ll_1112", "ll_1213", "ll_1314", "ll_1415"):
    GROUPS[("Ronaldo", k)] = "Ronaldo Clasicos 2009-15"
ORDER = ["Mbappe PSG 2021-23", "Messi Barcelona 2010-12", "Ronaldo Real Madrid 2015-16",
         "Mbappe World Cup 2018", "Mbappe World Cup 2022", "Ronaldo Clasicos 2009-15"]
for df in (agg, sh, ca, to):
    df["g"] = [GROUPS.get(k) for k in zip(df["player"], df["comp"])]
n90 = agg.dropna(subset=["g"]).groupby("g")["minutes"].sum() / 90

ca["speed"] = np.where(ca["dur"] > 0, ca["d"] / ca["dur"].clip(lower=0.01), 0)
fast = (ca["speed"] >= 6) & (ca["dur"] >= 1)
into_box = (ca["x1"] >= 102) & ca["y1"].between(18, 62) & ~((ca["x0"] >= 102) & ca["y0"].between(18, 62))
op = sh[sh["stype"] == "Open Play"]

rows = []
for g in ORDER:
    c, t, s, a = ca[ca.g == g], to[to.g == g], op[op.g == g], agg[agg.g == g]
    f = fast[c.index]
    up, low, one = s[s.up], s[s.xg < 0.1], s[s.one_on_one]
    rows.append({
        "group": g, "minutes": round(n90[g] * 90),
        "carries 30m+ at sprint pace /90": (f & (c.d >= 30)).sum() / n90[g],
        "sprint-pace carries (10m+) into box /90": (f & (c.d >= 10) & into_box[c.index]).sum() / n90[g],
        "take-ons /90": len(t) / n90[g], "take-on success %": 100 * t.ok.mean(),
        "under pressure": f"{int(up.goal.sum())} of {len(up)}",
        "chances under 0.10 xG": f"{int(low.goal.sum())} of {len(low)}",
        "one-on-ones": f"{int(one.goal.sum())} of {len(one)}",
        "open-play shots /90": len(s) / n90[g], "open-play goals /90": s.goal.sum() / n90[g],
        "pressures /90": a.pressures.sum() / n90[g],
    })
print(pd.DataFrame(rows).set_index("group").round(2).T.to_string())

# How Mbappe's game changed over time
keep = ["wc18", "euro20", "l1_2122", "l1_2223", "wc22", "euro24"]
m = agg[agg.player == "Mbappe"].groupby("comp").sum(numeric_only=True).reindex(keep)
k = m.minutes / 90
ms = op[op.player == "Mbappe"].groupby("comp").size().reindex(keep)
print("\nMbappe per 90 by competition")
print(pd.DataFrame({
    "through balls": m.through_balls / k, "passes into box": m.passes_into_box / k,
    "key passes": m.key_passes / k, "received in box": m.rec_box / k,
    "open-play shots": ms / k, "pressures": m.pressures / k,
}).round(2).T.to_string())

# Messi and Mbappe as team-mates
pair = links[links.comp.str.startswith("l1_") & links.src.isin(["Messi", "Mbappe"]) & links.dst.isin(["Messi", "Mbappe"])]
print("\nPasses between Messi and Mbappe, Ligue 1 2021-23")
print(pair.groupby("src").agg(passes=("dst", "size"), through_balls=("through", "sum"),
                              chances=("shot_assist", "sum"), goals=("goal_assist", "sum")).to_string())
