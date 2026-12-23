# Nasdaq API

> Earnings per share by quarter with estimates and surprises, and institutional ownership with the largest holders, for US-listed companies.

Canonical page: https://okdata.online/apis/nasdaq/

2 endpoints, $0.016 per call. Region: Global. No Nasdaq login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Nasdaq earnings per share](https://okdata.online/apis/nasdaq/earnings/list/) | `nasdaq.list.earnings` | FinancialReport[] | $0.016 per call · about 8 results per page |
| [Nasdaq institutional holdings](https://okdata.online/apis/nasdaq/institutional_holdings/list/) | `nasdaq.list.institutional_holdings` | FinancialReport[] | $0.016 per call · about 21 results per page |

## Good for

- Competitor monitoring: `nasdaq.list.earnings`, `nasdaq.list.institutional_holdings`
- Trend research: `nasdaq.list.earnings`
