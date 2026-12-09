# Taobao & Tmall API

> Product search, details with SKUs, buyer reviews and a shop's products.

Canonical page: https://okdata.online/apis/taobao/

7 endpoints, $0.029 to $0.086 per call. Region: Mainland China. No Taobao & Tmall login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Taobao product search](https://okdata.online/apis/taobao/products/search/) | `taobao.products.search` | Product[] | $0.058 per call · about 10 products per page |
| [Taobao product details](https://okdata.online/apis/taobao/products/get/) | `taobao.products.get` | Product | $0.043 per call |
| [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) | `taobao.products.reviews.list` | Review[] | $0.058 per call · about 20 reviews per page |
| [Taobao shop products](https://okdata.online/apis/taobao/shops/products/list/) | `taobao.shops.products.list` | Product[] | $0.058 per call · about 60 products per page |
| [Taobao shop profile](https://okdata.online/apis/taobao/shops/get/) | `taobao.shops.get` | Shop | $0.086 per call |
| [Taobao product Q&A](https://okdata.online/apis/taobao/products/questions/list/) | `taobao.products.questions.list` | Question[] | $0.043 per call · about 10 results per page |
| [Taobao product detail images](https://okdata.online/apis/taobao/products/detail_images/get/) | `taobao.products.detail_images.get` | ProductMedia | $0.029 per call |

## Good for

- Product research: `taobao.products.search`, `taobao.products.get`, `taobao.products.reviews.list`, `taobao.shops.products.list`, `taobao.products.questions.list`, `taobao.products.detail_images.get`
- Competitor monitoring: `taobao.products.search`, `taobao.products.get`, `taobao.shops.products.list`, `taobao.shops.get`
- Word of mouth: `taobao.products.reviews.list`, `taobao.products.questions.list`
