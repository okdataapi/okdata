# Question

> A shopper's question about a product and the answers shown with it, text only.

Canonical page: https://okdata.online/docs/objects/question/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Question ID. |
| `product_id` | string | The product asked about. |
| `text` | string | The question. |
| `answers` | string[] | The answers shown with the question, text only: who answered is left out. |
| `answer_count` | integer \| null | All answers it has; answers can hold fewer. |
| `published_at` | string \| null | When it was asked. |
| `url` | string \| null | The question page. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Question

- [Taobao product Q&A](https://okdata.online/apis/taobao/products/questions/list/) (`taobao.products.questions.list`): $0.06 per call · about 10 results per page
- [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/) (`trendyol.list.product_questions`): $0.012 per call · about 20 results per page
- [Wildberries product questions](https://okdata.online/apis/wildberries/products/questions/list/) (`wildberries.list.product_questions`): $0.012 per call · about 20 results per page
