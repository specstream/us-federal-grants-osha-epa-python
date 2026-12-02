"""Federal grants that close in one month, so a grant writer works the deadline calendar.

    python recipes/grants_closing.py
    python recipes/grants_closing.py --list /data/grants/closing/2027-01
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/grants/closing/2026-12', ['Closes', 'Agency', 'Title', 'Award ceiling'])
