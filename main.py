import json
import os
import sys
from pathlib import Path

LABEL = "router-alibi-wifi-124"
STAMP = {"who": LABEL, "gate_max": 140}


def shuttle():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print(json.dumps({"ok": False, "why": "entry.txt missing"}))
        return 1
    raw = source.read_bytes()
    text = raw.decode("utf-8")
    trimmed = text.strip()
    if not trimmed or len(trimmed) > 140:
        print(json.dumps({"ok": False, "why": "gate size"}))
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    dest = Path(folder)
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_bytes(raw)
    receipt = {
        "ok": True,
        "chars": len(trimmed),
        "bytes": len(raw),
        "target": str(target),
        "stamp": STAMP["who"],
    }
    print(json.dumps(receipt))
    print("relayed to", target, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(shuttle())
