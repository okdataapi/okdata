# Question

> 买家对商品的提问和显示的回答，只有文字。

网页版：https://okdata.online/zh/docs/objects/question/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 问题 ID。 |
| `product_id` | string | 被问的商品 ID。 |
| `text` | string | 问题内容。 |
| `answers` | string[] | 显示的回答，只有文字，不带回答人。 |
| `answer_count` | integer \| null | 一共有多少个回答；answers 里可能少于这个数。 |
| `published_at` | string \| null | 提问时间。 |
| `url` | string \| null | 问题页面。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Question 的接口

- [淘宝商品问大家](https://okdata.online/zh/apis/taobao/products/questions/list/) (`taobao.products.questions.list`): $0.06/次 · 每页约 10 条结果
- [Trendyol 商品问答](https://okdata.online/zh/apis/trendyol/products/questions/list/) (`trendyol.list.product_questions`): $0.012/次 · 每页约 20 条结果
- [Wildberries 商品问答](https://okdata.online/zh/apis/wildberries/products/questions/list/) (`wildberries.list.product_questions`): $0.012/次 · 每页约 20 条结果
