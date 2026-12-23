# eBay API

> Live listings, listing details, what items actually sold for, and sellers' listings.

Canonical page: https://okdata.online/apis/ebay/

5 endpoints, $0.0025 to $0.005 per call. Region: Global. No eBay login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [eBay listing search](https://okdata.online/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.0035 per call · about 20 products per page |
| [eBay listing details](https://okdata.online/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.0025 per call |
| [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.0035 per call · about 20 products per page |
| [eBay seller profile](https://okdata.online/apis/ebay/sellers/get/) | `ebay.get.seller` | Shop | $0.0025 per call |
| [An eBay seller's sold items](https://okdata.online/apis/ebay/sellers/sold/list/) | `ebay.list.seller_sold_products` | Product[] | $0.005 per call · about 100 products per page |

## Good for

- Product research: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`, `ebay.get.seller`, `ebay.list.seller_sold_products`
- Competitor monitoring: `ebay.products.search`, `ebay.get.seller`, `ebay.list.seller_sold_products`
- Trend research: `ebay.products.sold.list`
