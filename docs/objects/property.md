# Property

> A home on a property site: address, status, price, beds, baths, area, year built, value estimates and the last sale.

Canonical page: https://okdata.online/docs/objects/property/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | The home's id on the site: Realtor.com's property id, Zillow's zpid. |
| `url` | string \| null | The home's page on the site. |
| `address` | string \| null | Street address, with the unit where there is one. |
| `city` | string \| null | City. |
| `state` | string \| null | Two-letter US state code. |
| `postal_code` | string \| null | ZIP code. |
| `status` | string \| null | for_sale, sold, for_rent…, as the site puts it, in lowercase. |
| `price` | number \| null | The price the site shows: the asking price, or the sale price once sold. |
| `currency` | string \| null | ISO 4217 currency code of the prices. |
| `type` | string \| null | single_family, condos, townhomes…, as the site puts it, in lowercase. |
| `beds` | number \| null | Bedrooms. |
| `baths` | number \| null | Bathrooms. |
| `area_sqft` | number \| null | Interior area in square feet. |
| `lot_sqft` | number \| null | Lot area in square feet. |
| `year_built` | integer \| null | Year built. |
| `listed_at` | string \| null | When it was listed, ISO 8601 in UTC, where given. |
| `sold_at` | string \| null | When it last sold, ISO 8601 in UTC, where given. |
| `sold_price` | number \| null | The price it last sold for, where given. |
| `estimate` | number \| null | The site's estimate of the home's value (Zillow's Zestimate), where given. |
| `rent_estimate` | number \| null | The site's estimate of the monthly rent, where given. |
| `tax_assessed_value` | number \| null | The value assessed for property tax, where given. |
| `days_on_market` | integer \| null | Days on the site, as the site counts them. |
| `broker` | string \| null | The listing brokerage, a business, where given; never an agent. |
| `image_url` | string \| null | A photo of the home, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Property

- [Realtor.com home search](https://okdata.online/apis/realtor/properties/search/) (`realtor.search.properties`): $0.0035 per call · about 20 results per page
- [Realtor.com home details](https://okdata.online/apis/realtor/properties/get/) (`realtor.get.property`): $0.0035 per call
- [Zillow home search](https://okdata.online/apis/zillow/properties/search/) (`zillow.search.properties`): $0.0035 per call · about 20 results per page
- [Zillow home details](https://okdata.online/apis/zillow/properties/get/) (`zillow.get.property`): $0.0035 per call
