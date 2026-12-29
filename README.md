# Study Abroad Toolkit

A first-year university budget comparison tool for international students, prepared for [studyoverseehq-star](https://github.com/studyoverseehq-star). Runs offline with no external libraries or analytics.

## Try it

Open index.html in a modern browser. Alternatively run `python -m http.server 8000` from this folder and visit http://localhost:8000.

1. Choose a currency. USD starts with three fictional examples. Edit or remove all examples before comparing real offers.
2. Add a university for each offer. Use current university fee schedules and housing quotes. Convert all amounts to the same currency yourself before entering them.
3. Include recurring transport and utilities in other monthly costs. Include flights, visa fees, books and insurance in one-time costs if paid once. Avoid double counting.
4. Choose Print / Save PDF to keep a copy.

First-year cost = tuition + months × (rent + groceries + other monthly costs) + one-time costs − scholarships, with a minimum of zero. For example, 10,000 tuition + 10 × 800 living expenses + 500 fees − 1,200 aid = 17,300. Use only confirmed first-year funding. If your lease runs longer than your stay, budget for the full lease.

Each currency has an independent shortlist. No exchange rates are fetched. Estimates use two decimal places and do not establish visa funding eligibility. Data stays in browser storage, which may be unavailable for local files or cleared in private browsing. Anyone using the same browser profile may see saved plans.

## Publish on GitHub Pages

1. Sign in to GitHub as studyoverseehq-star and create a public repository named study-abroad-toolkit.
2. Extract the ZIP. Choose **uploading an existing file** on the empty repository page. Upload the files inside the extracted folder, keeping index.html at the repository root. Commit to main.
3. Under **Settings → Pages**, select **Deploy from a branch**, then **main** and **/(root)**. Save.
4. Once deployment finishes, use **Visit site** and test a comparison. Add the live link to the repository's About section.

## Contributing

Open an issue with steps to reproduce and fictional budget data. For changes, fork the project, edit index.html, and submit a pull request with test results. Keep the app usable offline and test narrow screens.

For browser tests with Python 3, run `python -m pip install playwright`, `python -m playwright install chromium`, then `python test.py`. The test serves the local HTML through a mocked browser request.

## License

Apache License 2.0. See [LICENSE](LICENSE).
