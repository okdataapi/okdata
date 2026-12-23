# Zillow API

> US homes by city, neighborhood or ZIP code, and one home's Zestimate, rent Zestimate, tax assessment and last sale. No agent contact details.

Canonical page: https://okdata.online/apis/zillow/

2 endpoints, $0.0035 per call. Region: Global. No Zillow login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Zillow home search](https://okdata.online/apis/zillow/properties/search/) | `zillow.search.properties` | Property[] | $0.0035 per call · about 20 results per page |
| [Zillow home details](https://okdata.online/apis/zillow/properties/get/) | `zillow.get.property` | Property | $0.0035 per call |

## Good for

- Product research: `zillow.search.properties`, `zillow.get.property`
- Trend research: `zillow.search.properties`
