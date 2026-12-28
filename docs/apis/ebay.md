# eBay API

> Live listings, listing details, what items actually sold for, sellers' listings and the feedback buyers left them, and search suggestions.

Canonical page: https://okdata.online/apis/ebay/

7 endpoints, $0.0025 to $0.007 per call. Region: Global. No eBay login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [eBay listing search](https://okdata.online/apis/ebay/products/search/) | `ebay.products.search` | Product[] | $0.0035 per call · about 20 products per page |
| [eBay listing details](https://okdata.online/apis/ebay/products/get/) | `ebay.products.get` | Product | $0.0025 per call |
| [eBay sold listings](https://okdata.online/apis/ebay/products/sold/list/) | `ebay.products.sold.list` | Product[] | $0.0035 per call · about 20 products per page |
| [eBay seller profile](https://okdata.online/apis/ebay/sellers/get/) | `ebay.get.seller` | Shop | $0.0025 per call |
| [An eBay seller's sold items](https://okdata.online/apis/ebay/sellers/sold/list/) | `ebay.list.seller_sold_products` | Product[] | $0.005 per call · about 100 products per page |
| [eBay search suggestions](https://okdata.online/apis/ebay/suggestions/list/) | `ebay.list.search_suggestions` | Trend[] | $0.007 per call · about 10 board entries per page |
| [eBay seller feedback](https://okdata.online/apis/ebay/sellers/reviews/list/) | `ebay.list.seller_reviews` | Review[] | $0.0025 per call · about 25 reviews per page |

## Good for

- Product research: `ebay.products.search`, `ebay.products.get`, `ebay.products.sold.list`, `ebay.get.seller`, `ebay.list.seller_sold_products`, `ebay.list.search_suggestions`
- Competitor monitoring: `ebay.products.search`, `ebay.get.seller`, `ebay.list.seller_sold_products`, `ebay.list.seller_reviews`
- Trend research: `ebay.products.sold.list`, `ebay.list.search_suggestions`
- Word of mouth: `ebay.list.seller_reviews`
