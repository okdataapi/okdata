# Realtor.com API

> US homes for sale, sold and for rent by ZIP code or city, and one home's details: price, beds, baths, area, year built and sale dates. No agent contact details.

Canonical page: https://okdata.online/apis/realtor/

2 endpoints, $0.0035 per call. Region: Global. No Realtor.com login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Realtor.com home search](https://okdata.online/apis/realtor/properties/search/) | `realtor.search.properties` | Property[] | $0.0035 per call · about 20 results per page |
| [Realtor.com home details](https://okdata.online/apis/realtor/properties/get/) | `realtor.get.property` | Property | $0.0035 per call |

## Good for

- Product research: `realtor.search.properties`, `realtor.get.property`
- Trend research: `realtor.search.properties`
