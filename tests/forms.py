from helpers.conjugation import causative, conjugate, passive
from helpers.groups import group
from helpers.stress import stress

VOICES = {"active": lambda v, w: v, "passive": lambda v, w: passive(v),
          "causative": lambda v, w: causative(v, w, False)}


def build(verb, weak):
    """Every form of one verb: group + stressed forms per voice, or the error name."""
    out = {"group": group(verb)}
    for name, make in VOICES.items():
        try:
            stem = make(verb, weak)
            rows = conjugate(stem, weak, False)
            is_passive = name == "passive" or group(stem)[:1] == "P"
            out[name] = [[stress(f, is_passive) for f in row] for row in rows]
        except Exception as exc:  # recorded so a new crash shows up as a diff
            out[name] = f"ERROR {type(exc).__name__}"
    return out
