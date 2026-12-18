"""Rewrite snapshot.json from the CURRENT code. Run only after you have checked
that the new output is linguistically right: the snapshot is the answer key."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tests.cases import CASES
from tests.forms import build

snap = {f"{v}|{w}": build(v, w) for v, w in CASES}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "snapshot.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(snap, fh, ensure_ascii=False, indent=1)
print(f"wrote {len(snap)} verbs to {path}")
