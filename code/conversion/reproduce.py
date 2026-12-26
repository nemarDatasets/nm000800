"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (metadata enrichment)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
from pathlib import Path
from collections import Counter

def signal_inventory(root, selection):
    tables = sorted(root.glob(selection["pattern"]))
    if len(tables) != selection["expected_tables"] or not all(p.is_file() for p in tables):
        raise ValueError(f"Expected {selection['expected_tables']} fNIRS tables in {root}")
    return {
        "recordings": [{"format": selection["format"], "path": p.name, "size": p.stat().st_size}
                       for p in tables],
        "exts": dict(Counter(p.suffix.lstrip(".").lower() for p in root.iterdir() if p.is_file())),
    }

selection = json.loads((Path(a.inputs) / "signal_selection.json").read_text())
meas = signal_inventory(Path(src), selection)
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
