# eBay API

> Live listings, listing details, what items actually sold for, and sellers' listings.

Canonical page: https://okdata.online/apis/ebay/

3 endpoints, $0.0025 to $0.0035 per call. Region: Global. No eBay login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [eBay listing search](https://okdata.online/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.0035 per call · about 20 products per page |
| [eBay listing details](https://okdata.online/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.0025 per call |
| [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.0035 per call · about 20 products per page |

## Good for

- Product research: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`
- Competitor monitoring: `ebay.products.search`
- Trend research: `ebay.products.sold.list`
