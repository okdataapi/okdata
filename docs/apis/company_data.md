# Company data API

> Companies worldwide: a company's profile by its domain, companies that fit a description, brands by name, and a company's peers and competitors. Company-level data only.

Canonical page: https://okdata.online/apis/company_data/

4 endpoints, $0.0025 to $0.045 per call. Region: Global. No Company data login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Company profile by domain](https://okdata.online/apis/company_data/companies/get/) | `company_data.get.company` | CompanyProfile | $0.022 per call |
| [Company search by description](https://okdata.online/apis/company_data/companies/search/) | `company_data.search.companies` | CompanyProfile[] | $0.007 per call · about 10 results per page |
| [Peers and competitors of a company](https://okdata.online/apis/company_data/companies/related/) | `company_data.related.companies` | CompanyProfile[] | $0.045 per call · about 10 results per page |
| [Brand lookup](https://okdata.online/apis/company_data/brands/search/) | `company_data.search.brands` | CompanyProfile[] | $0.0025 per call · about 10 results per page |

## Good for

- Competitor monitoring: `company_data.get.company`, `company_data.search.companies`, `company_data.related.companies`, `company_data.search.brands`
- Product research: `company_data.get.company`, `company_data.search.companies`, `company_data.search.brands`
