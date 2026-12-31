"""Local render progress. The worker checks cancellation between frames."""
import json
import os
import time
from pathlib import Path

_root = os.getenv("AVAAR_JOB_DIR")
_started = {}
_last = {}

def report(label, index, total, start, end):
    if not _root:
        return
    root = Path(_root)
    if (root / "cancel.request").exists():
        raise InterruptedError("Render cancelled")
    now = time.monotonic()
    elapsed = now - _started.setdefault(label, now)
    if index < total and now - _last.get(label, -10) < 0.5:
        return
    _last[label] = now
    data = dict(message=f"{label} ({index}/{total})", progress=start + int((end-start)*index/max(total,1)))
    import torch
    if torch.cuda.is_available():
        free, total_bytes = torch.cuda.mem_get_info()
        data["vram_mb"] = round((total_bytes-free)/1048576)
        data["vram_total_mb"] = round(total_bytes/1048576)
    if index >= 3 and elapsed > 1 and index < total:
        data["stage_seconds"] = max(1,round(elapsed*(total-index)/index))
    try:
        temp = root / "progress.tmp"
        temp.write_text(json.dumps(data), encoding="utf8")
        temp.replace(root / "progress.json")
    except OSError:
        pass  # Telemetry must never break an otherwise valid render.
