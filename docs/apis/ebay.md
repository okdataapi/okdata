# eBay API

> Live listings, listing details, what items actually sold for, and sellers' listings.

Canonical page: https://okdata.online/apis/ebay/

4 endpoints, $0.002 to $0.003 per call. Region: Global. No eBay login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [eBay listing search](https://okdata.online/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.003 per call · about 20 products per page |
| [eBay listing details](https://okdata.online/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.002 per call |
| [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.003 per call · about 20 products per page |
| [eBay seller listings](https://okdata.online/apis/ebay/shops/products/list/) | `ebay.shops.products.list` | Product[] | $0.003 per call · about 20 products per page |

## Good for

- Product research: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`
- Competitor monitoring: `ebay.products.search`, `ebay.shops.products.list`
- Trend research: `ebay.products.sold.list`
