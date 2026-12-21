# LinkedIn 广告库搜索 API

> 按广告主名称或关键词搜 LinkedIn 广告库，每页 24 条，可按国家和投放日期筛：广告主、标题、文案、图片或视频、行动按钮和广告类型。

网页版：https://okdata.online/zh/apis/linkedin/ads/search/

- **接口**：`GET /v1/linkedin/search/ads`
- **ID**：`linkedin.search.ads`
- **价格**：$0.005/次 · 每页约 24 条广告
- **返回**：一页约 24 条广告（`data.items`，Ad 对象）
- **状态**：预览
- **适合**：广告情报、竞品监控

## 价格

每次调用 $0.005，返回一页，约 24 条广告。抓 1,000 条广告大约要 42 次调用，合计 $0.21。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `advertiser` | string | 否 |  | 广告主名称。advertiser 和 query 二选一。（例：`microsoft`） |
| `query` | string | 否 |  | 广告里的关键词。advertiser 和 query 二选一。（例：`cloud security`） |
| `country` | string | 否 |  | 只看在这些国家投放的广告（ISO 代码，逗号分隔）。（例：`US`） |
| `since` | string | 否 |  | 在这天及以后投放（YYYY-MM-DD），需同时给 until。（例：`2026-01-01`） |
| `until` | string | 否 |  | 在这天及以前投放（YYYY-MM-DD），需同时给 since。（例：`2026-09-01`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Ad](https://okdata.online/zh/docs/objects/ad/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 广告在广告库里的 ID。 |
| `url` | string | 广告在广告库里的链接。 |
| `advertiser` | AdvertiserRef | 投放广告的广告主。 |
| `title` | string \| null | 广告标题（有的话）。 |
| `text` | string | 广告文案，纯文本；没有则为空字符串。 |
| `format` | string \| null | 素材形式；dynamic 指平台按观众动态拼装（商品目录广告）。 |
| `images` | string[] \| null | 素材图片地址。 |
| `videos` | string[] \| null | 素材视频地址。 |
| `landing_url` | string \| null | 广告落地页。 |
| `cta` | string \| null | 行动按钮文字。 |
| `platforms` | string[] \| null | 投放位置，如 facebook、instagram。 |
| `active` | boolean \| null | 是否仍在投放。 |
| `first_shown_at` | string \| null | 首次展示时间，ISO 8601，UTC。 |
| `last_shown_at` | string \| null | 最近展示时间，ISO 8601，UTC。 |
| `reach` | string \| null | 广告库公布的触达人数：区间（如 1K-10K）或人数（Meta 广告的欧盟触达）；未公布为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/linkedin/search/ads" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'advertiser=microsoft'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/linkedin/search/ads",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"advertiser": "microsoft"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["advertiser"]["name"], row["first_shown_at"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/linkedin/search/ads');
url.searchParams.set('advertiser', "microsoft");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.advertiser.name, row.first_shown_at, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "linkedin.search.ads",
    "advertiser": "microsoft"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「LinkedIn 广告库搜索」总结这些广告主打什么卖点、推什么优惠、从什么时候开始投。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1856995242318099",
        "url": "https://www.facebook.com/ads/library/?id=1856995242318099",
        "advertiser": {
          "id": "30147264485",
          "name": "Stanley 1913",
          "url": "https://www.facebook.com/Stanley1913/"
        },
        "title": "The Holiday Collection",
        "text": "Great gifts. Under $50. No compromise.",
        "format": "carousel",
        "images": [
          "https://cdn.example.com/ad/1.jpg"
        ],
        "videos": null,
        "landing_url": "https://www.stanley1913.com/collections/gifts-under-50",
        "cta": "Shop now",
        "platforms": [
          "facebook",
          "instagram"
        ],
        "active": true,
        "first_shown_at": "2026-11-10T08:00:00Z",
        "last_shown_at": "2026-11-11T08:00:00Z",
        "reach": null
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
    "capability": "linkedin.search.ads",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### LinkedIn 广告库搜索接口多少钱？

每次调用 $0.005，返回一页，约 24 条广告。抓 1,000 条广告大约要 42 次调用，合计 $0.21。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.005 的调用。

### 需要LinkedIn账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是LinkedIn上的公开数据，不会用到你自己的LinkedIn账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### LinkedIn不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## LinkedIn的其他接口

- [LinkedIn 职位搜索](https://okdata.online/zh/apis/linkedin/jobs/search/)：$0.075/次 · 每页约 10 条结果
- [LinkedIn 职位详情](https://okdata.online/zh/apis/linkedin/jobs/get/)：$0.075/次
- [LinkedIn 公司主页](https://okdata.online/zh/apis/linkedin/companies/get/)：$0.075/次
- [LinkedIn 公司搜索](https://okdata.online/zh/apis/linkedin/companies/search/)：$0.009/次 · 每页约 10 个账号
- [LinkedIn 公司职位](https://okdata.online/zh/apis/linkedin/companies/jobs/list/)：$0.075/次 · 每页约 10 条结果
- [LinkedIn 公司动态](https://okdata.online/zh/apis/linkedin/companies/posts/list/)：$0.12/次 · 每页约 10 条帖子
- [LinkedIn 帖子详情](https://okdata.online/zh/apis/linkedin/posts/get/)：$0.022/次
- [LinkedIn 帖子搜索](https://okdata.online/zh/apis/linkedin/posts/search/)：$0.005/次 · 每页约 10 条帖子
- [LinkedIn 帖子评论](https://okdata.online/zh/apis/linkedin/posts/comments/list/)：$0.12/次 · 每页约 10 条评论
- [LinkedIn 广告详情](https://okdata.online/zh/apis/linkedin/ads/get/)：$0.005/次
- [LinkedIn 视频字幕](https://okdata.online/zh/apis/linkedin/posts/transcript/get/)：$0.005/次
- [LinkedIn 个人帖子](https://okdata.online/zh/apis/linkedin/users/posts/list/)：$0.12/次 · 每页约 20 条帖子
