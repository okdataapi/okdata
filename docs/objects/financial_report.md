# FinancialReport

> One set of figures about a listed company or a token: a financial statement for one period, a section of key statistics, earnings per share for a quarter, analysts' ratings, institutional ownership, or a token's supply or exchange listings.

Canonical page: https://okdata.online/docs/objects/financial_report/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `symbol` | string | The ticker; for a token, its symbol or the project's name. |
| `report` | string | What the figures are: income_statement, balance_sheet or cash_flow; a statistics section (valuation, ratios, dividends…); earnings; recommendations or rating_change; ownership or holder; supply or listings for a token. |
| `name` | string \| null | Who the row comes from when that is not the company: the analyst firm of a rating change, the institution of a holding. |
| `period` | string \| null | The period as the source labels it: 12M or 3M for a statement, Dec 2025 for a quarter, 0m for this month and -1m for the one before for recommendations. |
| `period_end` | string \| null | The last day of the period, or the date of a report or filing (YYYY-MM-DD); for a rating change, when it was made (ISO 8601 in UTC). |
| `currency` | string \| null | ISO 4217 currency code of the amounts. |
| `values` | object | The figures, by name, as numbers where they are numbers (percentages as 34.2 for 34.2%) and as text otherwise; each endpoint lists its names. |
| `summary` | string \| null | A sentence that sums the figures up, where the source gives one. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a FinancialReport

- [Yahoo Finance financial statements](https://okdata.online/apis/yahoo_finance/financials/list/) (`yahoo_finance.list.financial_statements`): $0.0035 per call · about 16 results per page
- [Yahoo Finance analyst ratings](https://okdata.online/apis/yahoo_finance/analyst_ratings/list/) (`yahoo_finance.list.analyst_ratings`): $0.0035 per call · about 100 results per page
- [Stock Analysis key statistics](https://okdata.online/apis/stockanalysis/statistics/list/) (`stockanalysis.list.statistics`): $0.016 per call · about 20 results per page
- [Nasdaq earnings per share](https://okdata.online/apis/nasdaq/earnings/list/) (`nasdaq.list.earnings`): $0.016 per call · about 8 results per page
- [Nasdaq institutional holdings](https://okdata.online/apis/nasdaq/institutional_holdings/list/) (`nasdaq.list.institutional_holdings`): $0.016 per call · about 21 results per page
- [Token supply](https://okdata.online/apis/crypto/supply/get/) (`crypto.get.supply`): $0.022 per call
- [Token exchange listings](https://okdata.online/apis/crypto/listings/get/) (`crypto.get.listings`): $0.022 per call
- [Token supply history](https://okdata.online/apis/crypto/supply/history/) (`crypto.history.supply`): $0.022 per call · about 90 results per page
