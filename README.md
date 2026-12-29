# Study Abroad Toolkit

[Open the planner](https://studyoverseehq-star.github.io/study-abroad-toolkit/) · [Report a bug](https://github.com/studyoverseehq-star/study-abroad-toolkit/issues)

Compare first-year costs after scholarships, estimate the funding gap for a visa, and keep track of applications. Free to use without registration.

## University finder

Search 953 listings across 20 countries by institution, city or country. Select your comparison currency under Compare offers first. Add a result and enter your own converted costs. Use Enter manually for missing universities.

Data comes primarily from the [Research Organization Registry](https://ror.org/) (CC0), with selected additional universities. ROR listings are not accreditation checks. Cities may refer to a main campus. Institution types are inferred from names. Some links were extracted from university websites and may change. Links marked Search open a Google search limited to the institution domain. Do not enter private data into searches.

Check your local consulate and university for current rules, tuition and deadlines. Directory dates refer to compilation. Individual policies and links have not all been independently verified.

## Planning an offer

- **Compare offers** keeps 22 independent currency lists. Remove fictional examples before choosing between offers.
- **Convert total** copies the selected net cost into a separate estimate. Choose the currency you pay in, then request a dated Frankfurter rate or type a bank quote expressed as destination units per source unit. Use Swap currencies to reverse the pair. Budget for fees separately.
- **Visa & funding** links to guidance and funding resources for 20 countries. Other destination supports manual estimates in any listed currency. Canada’s awards link covers UBC only. Check eligibility and dates at the source. The gap equals required evidence minus available funds, floored at zero. Application and other fees are added separately.
- **Checklist** saves six milestones on this browser.

## Privacy and offline use

Download index.html to use the calculators offline. The page loads Cloudflare Web Analytics when online to measure visits and page performance. It does not send budget entries to analytics. The optional rate request sends the currency pair to api.frankfurter.dev, which also sees normal network metadata such as your IP address. The amount stays local. Official resources open external websites. Funding and exchange figures are temporary. Shortlists and checklist progress persist on the same browser and origin when storage is available.

## Try it

Open index.html in a modern browser. Alternatively run `python -m http.server 8000` from this folder and visit http://localhost:8000.

1. Choose a currency. USD starts with three fictional examples. Edit or remove all examples before comparing real offers.
2. Add a university for each offer. Use current university fee schedules and housing quotes. Convert all amounts to the same currency yourself before entering them.
3. Include recurring transport and utilities in other monthly costs. Include flights, visa fees, books and insurance in one-time costs if paid once. Avoid double counting.
4. Choose Print / Save PDF to keep a copy.

First-year cost = tuition + months × (rent + groceries + other monthly costs) + one-time costs − scholarships, with a minimum of zero. For example, 10,000 tuition + 10 × 800 living expenses + 500 fees − 1,200 aid = 17,300. Use only confirmed first-year funding. If your lease runs longer than your stay, budget for the full lease.

Each currency has an independent shortlist. Exchange rates are fetched only on request. Estimates use two decimal places and do not establish visa funding eligibility. Data stays in browser storage, which may be unavailable for local files or cleared in private browsing. Anyone using the same browser profile may see saved plans.

## Contributing

Open an issue with steps to reproduce and fictional budget data. For changes, fork the project, edit index.html, and submit a pull request with test results. Keep the app usable offline and test narrow screens.

For browser tests with Python 3, run `python -m pip install playwright`, `python -m playwright install chromium`, then `python test.py`. The test serves the local HTML through a mocked browser request.

## License

Apache License 2.0. See [LICENSE](LICENSE).

## Project information

[Contributing](CONTRIBUTING.md) · [Roadmap](ROADMAP.md) · [Changes](CHANGELOG.md) · [Security](SECURITY.md) · [Conduct](CODE_OF_CONDUCT.md)
