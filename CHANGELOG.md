# Changes

## 4.1.1

- Count tool use, completed reports by destination and PDF requests automatically on the connected site. Remove the initial usage prompt.
- Add a Privacy link and an on/off switch. Keep previous declines and respect Global Privacy Control and Do Not Track. Feedback still requires an explicit submission.
- Test the default behaviour, stored preferences, disabled analytics, PDF exports and feedback. The calculation rules and reference amounts are unchanged.

## 4.1.0

- Generate a proof of funds PDF on the device, including the calculation, document checklist, evidence notes and links to official sources. Browser printing remains available.
- Add optional daily counts of completed reports by destination, tool use and PDF requests. The calculator works without a connection to the counter.
- Add three feedback choices with confirmation of receipt when the feedback service is configured. Keep the public GitHub issue route for bug reports.
- Add browser tests for privacy choices, counting rules, feedback failures and PDF output. The calculation rules and reference amounts from 4.0.1 are unchanged.

## 4.0.1

- Corrects the Canadian bank evidence example to six months of statements with documented income sources. IRCC also accepts other types of evidence.
- Uses IRCC’s first-year living expenses table outside Quebec for the applicable family size and filing date, including the 1 September 2026 change. Quebec, courses under 12 months and dates outside 2025–26 retain manual entry.
- Adds tests for both sides of the effective date, families of one through nine, manual entry and the statement guidance.

[IRCC proof of financial support](https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/study-permit/get-documents/financial-support.html)

## 4.0.0 candidate

- Makes student visa proof of funds the opening tool. A shared form covers the study plan, costs, financial evidence and a printable report.
- Adds separate calculations for the UK, United States, Canada, Germany, France, Netherlands and Ireland. Keeps manual targets for other destinations and special cases.
- Adds UK bank date and housing credit checks, funding confirmation, home-currency estimates and official guidance. Reference amounts are editable and require confirmation.
- Retains the university directory, offer comparisons, currency converter, checklist, feedback links and analytics. No proof of funds entries are saved to browser storage.
- Expands browser tests for local calculations, input validation, print layout, family cases, bank evidence and currency conversions.

## 3.1.0 candidate

Adds the University Finder, 20 destinations, manual funding estimates, PLN and mobile browser tests.

## 3.0.0

Updates the StudyOversee layout, displays cost differences, adds a currency swap button and labels checklist progress for screen readers. Includes offline Poppins fonts under the SIL Open Font License embedded in index.html.

## 2.0.0 candidate

Adds dated exchange estimates, a manual rate fallback, visa funding gaps, scholarship links and a saved checklist. Preserves v1 shortlist keys. Hides lowest-cost badges when mixing real and sample offers. Adds browser regression coverage and community templates.

## 1.0.0

Initial university budgeting tool with local shortlists, scholarship deductions and print support.
