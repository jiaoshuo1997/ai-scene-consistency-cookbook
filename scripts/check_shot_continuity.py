#!/usr/bin/env python3
"""Validate multi-angle storyboard JSON before batch scene rendering."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ALLOWED_FOCAL_MM = {22, 23, 24, 25, 28, 32, 35, 50, 85}


def validate_shotlist(payload: dict) -> dict[str, object]:
    stage_id = str(payload.get("stage_id", "")).strip()
    shots = payload.get("shots") or []
    errors: list[str] = []

    if not stage_id:
        errors.append("missing global stage_id")
    if not shots:
        errors.append("shots list is empty")

    seen_ids: set[str] = set()
    for idx, shot in enumerate(shots):
        sid = str(shot.get("id", f"shot_{idx}")).strip()
        if sid in seen_ids:
            errors.append(f"duplicate shot id: {sid}")
        seen_ids.add(sid)

        if str(shot.get("stage_id", stage_id)).strip() != stage_id:
            errors.append(f"{sid}: stage_id mismatch")

        lens = shot.get("lens_mm")
        if not isinstance(lens, int) or lens not in ALLOWED_FOCAL_MM:
            errors.append(f"{sid}: unsupported lens_mm={lens}")

        yaw = shot.get("yaw_deg")
        if not isinstance(yaw, (int, float)) or not (0 <= yaw < 360):
            errors.append(f"{sid}: yaw_deg must be in [0, 360)")

    return {
        "valid": len(errors) == 0,
        "stage_id": stage_id,
        "shot_count": len(shots),
        "errors": errors,
    }


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/check_shot_continuity.py <shotlist.json>")
        sys.exit(1)
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    report = validate_shotlist(data)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not report["valid"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
