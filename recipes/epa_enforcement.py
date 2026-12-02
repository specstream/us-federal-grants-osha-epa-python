"""Facilities with EPA enforcement: formal actions, penalties, significant noncompliance and federal cases from EPA ECHO.

    python recipes/epa_enforcement.py
    python recipes/epa_enforcement.py --list /data/environmental-compliance/penalties-1m-plus
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/environmental-compliance', ['Latest enforcement action', 'Facility', 'City', 'State', 'Programs', 'Penalties, five years'])
