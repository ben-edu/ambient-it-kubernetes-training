#!/usr/bin/env python3
"""Valider le calendrier pédagogique officiel, sans dépendance externe ni écriture.

Exécuter à la racine du dépôt : python3 tools/check_timetable.py
Les validations portent sur la PLANIFICATION, pas sur la réussite des tests.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "teaching" / "TIMETABLE.json"
EXPECTED = {f"J{day}-{n:02d}" for day, total in ((1, 15), (2, 17), (3, 12)) for n in range(1, total + 1)}
ERRORS = []


def clock_minutes(value):
    try:
        h, m = map(int, value.split(":"))
        if not (0 <= h <= 23 and 0 <= m <= 59):
            raise ValueError(value)
        return h * 60 + m
    except (ValueError, AttributeError):
        ERRORS.append(f"Invalid clock time: {value!r}")
        return 0


def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    sessions = data.get("sessions", [])
    if len(sessions) != 6:
        ERRORS.append(f"Expected 6 half-days, got {len(sessions)}")

    covered, block_ids = set(), set()
    theory_total = practice_total = 0

    for session in sessions:
        label = session["key"]
        previous_end = None
        t = p = 0
        for block in session["blocks"]:
            ident = block["id"]
            if ident in block_ids:
                ERRORS.append(f"Duplicate block ID {ident}")
            block_ids.add(ident)
            start, end = clock_minutes(block["start"]), clock_minutes(block["end"])
            if end <= start:
                ERRORS.append(f"{ident}: nonpositive duration")
            if previous_end is not None and start != previous_end:
                ERRORS.append(f"{ident}: timetable gap/overlap")
            previous_end = end
            bt, bp = block["theory_min"], block["practice_min"]
            if end - start != bt + bp:
                ERRORS.append(f"{ident}: expected {end-start} min, got T{bt}+P{bp}")
            t += bt
            p += bp
            covered.update(block["official_ids"])
            if block.get("status") == "EXECUTED_PASS" and not block.get("test_refs"):
                ERRORS.append(f"{ident}: cannot PASS without test_refs")
            actual_fields = ("actual_start", "actual_end", "actual_theory_min", "actual_practice_min")
            if any(block.get(k) is not None for k in actual_fields):
                if not all(block.get(k) is not None for k in actual_fields):
                    ERRORS.append(f"{ident}: incomplete actual timing fields")

        morning = session.get("part") == "morning"
        expected_start, expected_end = (9*60, 12*60+30) if morning else (13*60+30, 17*60)
        if (clock_minutes(session["blocks"][0]["start"]), previous_end) != (expected_start, expected_end):
            ERRORS.append(f"{label}: missing contract time window")
        if t+p != 210:
            ERRORS.append(f"{label}: total {t+p} min, expected 210")
        theory_total += t
        practice_total += p
        print(f"{label}: theory={t} min, practice={p} min, blocks={len(session['blocks'])}")

    missing = EXPECTED - covered
    extra = covered - EXPECTED
    if missing:
        ERRORS.append(f"Missing official IDs: {sorted(missing)}")
    if extra:
        ERRORS.append(f"Unknown official IDs: {sorted(extra)}")

    print(f"Total: theory={theory_total} min, practice={practice_total} min; coverage={len(covered)}/44")
    print(f"Planned ratio: practice={100*practice_total/(theory_total+practice_total):.1f}%")
    if practice_total/(theory_total+practice_total) < 0.60:
        ERRORS.append("Practice ratio below 60%")
    if ERRORS:
        for message in ERRORS:
            print("ERROR: " + message, file=sys.stderr)
        sys.exit(1)
    print("PLAN VALID (timing and ID coverage only; no lab has been executed).")


if __name__ == "__main__":
    main()
