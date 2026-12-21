# Trustpilot API

> How customers rate a business by its website: TrustScore, star breakdown and the reviews themselves.

Canonical page: https://okdata.online/apis/trustpilot/

2 endpoints, $0.0035 per call. Region: Global. No Trustpilot login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Trustpilot company profile](https://okdata.online/apis/trustpilot/companies/get/) | `trustpilot.companies.get` | Shop | $0.0035 per call |
| [Trustpilot reviews](https://okdata.online/apis/trustpilot/companies/reviews/list/) | `trustpilot.companies.reviews.list` | Review[] | $0.0035 per call · about 20 reviews per page |

## Good for

- Word of mouth: `trustpilot.companies.get`, `trustpilot.companies.reviews.list`
- Competitor monitoring: `trustpilot.companies.get`, `trustpilot.companies.reviews.list`
