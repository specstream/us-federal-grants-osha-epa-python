"""Facilities with Clean Water Act enforcement, by state.

    python recipes/epa_clean_water.py
    python recipes/epa_clean_water.py --list /data/environmental-compliance/program/clean-water-act/louisiana
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/environmental-compliance/program/clean-water-act', ['Latest enforcement action', 'Facility', 'City', 'State', 'Penalties, five years'])
