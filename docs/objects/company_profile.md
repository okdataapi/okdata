# CompanyProfile

> A company: what it does, its industry, size, founding year, headquarters, funding and its pages on other sites.

Canonical page: https://okdata.online/docs/objects/company_profile/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass to the platform's other endpoints: the company's domain. |
| `rank` | integer \| null | Position in a ranking or list, from 1; null for a lookup. |
| `name` | string | The company or brand name. |
| `domain` | string \| null | The company's website domain. |
| `description` | string \| null | What the company does, in its own words. |
| `industry` | string \| null | The industry, as the source names it. |
| `type` | string \| null | private, public…, as the source puts it. |
| `employees` | integer \| null | Headcount, where given. |
| `size` | string \| null | Headcount range as the source gives it, such as 1001-5000. |
| `founded` | integer \| null | Year founded. |
| `country` | string \| null | Country of the headquarters, as a two-letter code (US, IE…). |
| `city` | string \| null | City of the headquarters. |
| `address` | string \| null | Street address of the headquarters, where given. |
| `logo_url` | string \| null | Link to the company's logo, where given. |
| `links` | object \| null | The company's own pages on other sites, by site: linkedin, x, facebook, instagram, youtube, github, crunchbase… |
| `funding_usd` | number \| null | Total funding raised, in USD, where known. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a CompanyProfile

- [Company profile by domain](https://okdata.online/apis/company_data/companies/get/) (`company_data.get.company`): $0.022 per call
- [Company search by description](https://okdata.online/apis/company_data/companies/search/) (`company_data.search.companies`): $0.007 per call · about 10 results per page
- [Peers and competitors of a company](https://okdata.online/apis/company_data/companies/related/) (`company_data.related.companies`): $0.045 per call · about 10 results per page
- [Brand lookup](https://okdata.online/apis/company_data/brands/search/) (`company_data.search.brands`): $0.0025 per call · about 10 results per page
