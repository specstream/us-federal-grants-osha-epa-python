"""OSHA citations under one standard, such as fall protection duty in construction (1926.501).

    python recipes/osha_fall_protection.py
    python recipes/osha_fall_protection.py --list /data/osha-violations/standard/1910-1200
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/osha-violations/standard/1926-501', ['Latest citation issued', 'Establishment', 'City', 'State', 'Current penalty'])
