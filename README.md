# US federal grants, OSHA inspections and EPA enforcement in Python

Python recipes for three US federal datasets, kept by [SpecStream](https://specstream.ai/data/grants?src=gh-grants-osha-epa), the live web data engine: open and forecast grant opportunities from Grants.gov, OSHA inspections with citations and penalties, and facilities with EPA enforcement from EPA ECHO. Every row carries the official record it was read from. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Period | Lists | Page |
|---|---|---|---|---|
| Open federal grants | 1,097 | open and forecast on Grants.gov on the day of each build | 112, by agency, category, eligible applicant and closing month | [/data/grants](https://specstream.ai/data/grants) |
| OSHA inspections with citations | 177,584 | citations November 18, 2021 to October 13, 2026 | 5,917, by state, city, industry, severity and standard cited | [/data/osha-violations](https://specstream.ai/data/osha-violations) |
| Facilities with EPA enforcement | 58,260 | the five years to November 29, 2026 | 1,300, by state, city, industry, program and penalty size | [/data/environmental-compliance](https://specstream.ai/data/environmental-compliance) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/us-federal-grants-osha-epa-python
cd us-federal-grants-osha-epa-python

python recipes/open_grants.py               # no key, no install
python recipes/grants_closing.py
python recipes/osha_violations.py
python recipes/osha_fall_protection.py
python recipes/epa_enforcement.py
python recipes/epa_clean_water.py
```

```
Open federal grant opportunities: 1,097 rows, open and forecast opportunities on Grants.gov on the build day
https://specstream.ai/data/grants

Closes      Agency                                    Title                                     Award ceiling  Opportunity number
2027-01-07  Office for Victims of Crime               OJP FY 2026 Invited to Apply Kayla Hamil  200000         O-OVC-2026-172830
2026-12-01  Small Business Administration             FY26 (2) Congressional Directed Spending  1000000        SB-OCFCS-26-002
2026-12-30  Health Resources and Services Administra  Fiscal Year (FY) 2027 Service Area Compe  19182000       HRSA-27-006
...
```

Without a key, each prints the 10 newest rows. Narrow any dataset by agency, eligibility, state, city, industry, standard or program:

```bash
python find_lists.py nonprofits --family grants
#       645  $    32.25  /data/grants/eligible/nonprofits-501-c-3
#       376  $    18.80  /data/grants/eligible/nonprofits-without-501-c-3-status/open-now
python find_lists.py texas construction --family osha-violations
#     3,196  $   111.96  /data/osha-violations/industry/construction/texas
#       496  $    24.80  /data/osha-violations/standard/1926-1053/texas
python find_lists.py louisiana --family environmental-compliance
#     4,924  $   129.24  /data/environmental-compliance/state/louisiana
#     3,414  $   114.14  /data/environmental-compliance/program/clean-water-act/louisiana

python recipes/open_grants.py --list /data/grants/eligible/small-businesses
python recipes/osha_violations.py --list /data/osha-violations/industry/construction/texas
python recipes/epa_enforcement.py --list /data/environmental-compliance/penalties-1m-plus
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/osha_violations.py --list /data/osha-violations/state/texas --rows --max-cents 0         # only prices them
python recipes/osha_violations.py --list /data/osha-violations/state/texas --rows --max-cents 2000 --csv texas-osha.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/us-federal-grants-osha-epa-python && SPECSTREAM_API_KEY=... python recipes/open_grants.py --list /data/grants/eligible/nonprofits-501-c-3 --rows --new-only --max-cents 300 --csv new-grants.csv
```

Each run takes only the rows your key has not had. A grant writer or a university research office works every new opportunity its applicants qualify for; a safety consultant, an insurer's loss control team or a staffing firm calls the sites OSHA just cited; an environmental consultant, a compliance software seller or a lender's diligence team works the facilities with new EPA actions and penalties.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/grants")                                          # rows, columns, period, last update
sample("/data/osha-violations")                                   # the 10 newest rows, free
find_lists("clean air", family="environmental-compliance")        # sub-lists by state, program and penalty size
rows("/data/environmental-compliance/state/texas", max_cents=0)   # only prices the rows waiting
rows("/data/grants", max_cents=500, new_only=True)                # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file has `buy()` for a whole list, and `web_search()` and `extract()` for the live web.

## Test

```bash
python -m unittest discover -s tests -v
```

The tests run against a local fake of the API, with null and empty fields, so they need no key and spend nothing.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Federal grants: [specstream.ai/data/grants](https://specstream.ai/data/grants)
* OSHA violations: [specstream.ai/data/osha-violations](https://specstream.ai/data/osha-violations)
* EPA enforcement: [specstream.ai/data/environmental-compliance](https://specstream.ai/data/environmental-compliance)
* Foundation grants, for funder research: [specstream.ai/data/funders](https://specstream.ai/data/funders)
* Every dataset: [specstream.ai/data](https://specstream.ai/data)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Expiring contracts refreshed daily: [specstream.ai/data/expiring-contracts](https://specstream.ai/data/expiring-contracts)
* Open sample with a DOI: [US federal expiring contracts and EU UK public tenders 2026](https://zenodo.org/records/24808928)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
