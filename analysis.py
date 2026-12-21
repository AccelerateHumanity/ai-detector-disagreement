"""Reproduces the AI Detector Disagreement numbers from the AI Humanizer Benchmark
(December 2026 cycle, CC BY 4.0).
Scores are the chance the text is HUMAN (1 = human, 0 = AI); the benchmark's bypass rates match this reading. Usage: python analysis.py PATH/TO/data/cycles/2026-12"""
import json, sys, csv, os
cyc = sys.argv[1] if len(sys.argv) > 1 else "src/data/cycles/2026-12"
rows = json.load(open(os.path.join(cyc, "detector-scores.json"), encoding="utf-8"))
D = ["quillbot", "grammarly", "copyleaks", "gptzero", "pangram", "originality", "zerogpt"]
rows = [r for r in rows if all(r["scores"].get(d) is not None for d in D)]
n = len(rows)
def split(r, c): s = [r["scores"][d] >= c for d in D]; return any(s) and not all(s)
print("texts", n)
for d in D: print(f"{d:12s} human {sum(r['scores'][d] >= 0.5 for r in rows) / n:.0%}")
sp = sum(split(r, 0.5) for r in rows)
print("split@0.5", sp, f"{sp/n:.0%}")
print("all AI", sum(all(r["scores"][d] < 0.5 for d in D) for r in rows),
      "all human", sum(all(r["scores"][d] >= 0.5 for d in D) for r in rows))
conf = sum(min(r["scores"][d] for d in D) <= 0.2 and max(r["scores"][d] for d in D) >= 0.8 for r in rows)
print("confident split", conf, f"{conf/n:.0%}")
with open("cutoff_sweep.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["cutoff", "texts_split", "share_split"])
    for c in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
        k = sum(split(r, c) for r in rows); w.writerow([c, k, round(k / n, 4)]); print("cutoff", c, f"{k/n:.0%}")
with open("disagreement_per_text.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["test_id", "humanizer"] + D + ["n_called_human_at_0.5", "detectors_split_at_0.5", "confident_split"])
    for r in rows:
        s = r["scores"]
        w.writerow([r["test_id"], r["humanizer"]] + [s[d] for d in D] + [sum(s[d] >= 0.5 for d in D), split(r, 0.5),
                    min(s[d] for d in D) <= 0.2 and max(s[d] for d in D) >= 0.8])
