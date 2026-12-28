# 淘宝商品问大家 API

> 淘宝或天猫商品「问大家」里的提问和显示的回答，只有文字，带提问时间和回答数。不含昵称和账号。

网页版：https://okdata.online/zh/apis/taobao/products/questions/list/

- **接口**：`GET /v1/taobao/products/questions/list`
- **ID**：`taobao.products.questions.list`
- **价格**：$0.06/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，Question 对象）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.06，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $6.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 淘宝或天猫商品 ID：item.taobao.com 或 detail.tmall.com 链接里 id= 后面的数字。（例：`708174321498`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Question](https://okdata.online/zh/docs/objects/question/)。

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

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/taobao/products/questions/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=708174321498'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/taobao/products/questions/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "708174321498"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/taobao/products/questions/list');
url.searchParams.set('id', "708174321498");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "taobao.products.questions.list",
    "id": "708174321498"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「淘宝商品问大家」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "589733491170",
        "product_id": "708174321498",
        "text": "最细的能做意式有压力吗？",
        "answers": [
          "咨询客服会好些"
        ],
        "answer_count": 5,
        "published_at": "2026-11-15T10:12:08Z",
        "url": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "taobao.products.questions.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### 淘宝商品问大家接口多少钱？

每次调用 $0.06，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $6.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要淘宝天猫账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是淘宝天猫上的公开数据，不会用到你自己的淘宝天猫账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 淘宝天猫不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 淘宝天猫的其他接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/)：$0.075/次 · 每页约 10 个商品
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/)：$0.06/次
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/)：$0.075/次 · 每页约 20 条评价
- [淘宝店铺商品](https://okdata.online/zh/apis/taobao/shops/products/list/)：$0.075/次 · 每页约 60 个商品
- [淘宝店铺信息](https://okdata.online/zh/apis/taobao/shops/get/)：$0.095/次
- [淘宝商品详情图](https://okdata.online/zh/apis/taobao/products/detail_images/get/)：$0.035/次
- [淘宝商品销量](https://okdata.online/zh/apis/taobao/products/sales/get/)：$0.06/次
- [淘宝热搜词](https://okdata.online/zh/apis/taobao/trends/list/)：$0.007/次 · 每页约 10 条榜单
- [淘宝类目商品](https://okdata.online/zh/apis/taobao/categories/products/list/)：$0.045/次 · 每页约 20 个商品
