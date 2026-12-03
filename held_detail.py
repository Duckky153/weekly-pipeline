"""The date behind two data-problem reasons on the page: a close date that has passed (H4) and a date after the export (H14).
It reads the same export through engine.py, changes no count, and writes site/data/held_detail.json. Run: python3 held_detail.py sample/scored"""
import json
import pathlib
import sys

import engine

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "site" / "data" / "held_detail.json"
FIELDS = [("create_date_t", "created"), ("last_contacted_t", "last contact"), ("last_activity_date_t", "last activity")]


def when(t, with_time):
    day = t.strftime("%b ") + str(t.day)
    if not with_time:
        return day
    hour = t.strftime("%I:%M").lstrip("0") + (" am" if t.hour < 12 else " pm")
    return day + ", " + hour


def build(folder):
    data = engine.load(folder)
    held = engine.held_out(data)
    out = {"export": "the export, " + engine.EXPORT_THIS.strftime("%a %b ") + str(engine.EXPORT_THIS.day) + " at 12:00 am", "deals": {}}
    for deal_id, rule in sorted(held.items()):
        d = data["this"][deal_id]
        if rule == "H4" and d["close_date_t"] is not None:
            out["deals"][deal_id] = "close date " + when(d["close_date_t"], False)
        elif rule == "H14":
            late = [(label, d[k]) for k, label in FIELDS if d.get(k) is not None and d[k] > engine.EXPORT_THIS]
            late += [("entered " + stage, t) for stage, t in d["entered"].items() if t is not None and t > engine.EXPORT_THIS]
            if d["stage"] in ("Won", "Lost") and d["close_date_t"] is not None and d["close_date_t"] > engine.EXPORT_THIS:
                late.append(("close date", d["close_date_t"]))
            if late:
                out["deals"][deal_id] = "; ".join(label + " " + when(t, True) for label, t in late)
    return out


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "sample/scored"
    OUT.write_text(json.dumps(build(folder), indent=1) + "\n")
    print("wrote", OUT.relative_to(HERE))
