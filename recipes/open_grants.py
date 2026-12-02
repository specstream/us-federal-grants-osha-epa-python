"""Open and forecast federal grant opportunities on Grants.gov: agency, eligibility, deadline, award ceiling and total funding.

    python recipes/open_grants.py
    python recipes/open_grants.py --list /data/grants/eligible/nonprofits-501-c-3
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/grants', ['Closes', 'Agency', 'Title', 'Award ceiling', 'Opportunity number'])
