# 相似网站 API

> 与某个域名相似的网站（竞品）：每个网站的类目、类目排名和相似程度。

网页版：https://okdata.online/zh/apis/similarweb/sites/competitors/list/

- **接口**：`GET /v1/similarweb/sites/competitors/list`
- **ID**：`similarweb.sites.competitors.list`
- **价格**：$0.0035/次 · 每页约 20 条结果
- **返回**：一页约 20 条结果（`data.items`，SiteTraffic 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `domain` | string | 是 |  | 网站域名，不带 https:// 和路径，例如 notion.so。（例：`notion.so`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [SiteTraffic](https://okdata.online/zh/docs/objects/site_traffic/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 域名。 |
| `url` | string \| null | 分析平台上的网站页。 |
| `category` | string \| null | 网站类目，平台原文。 |
| `global_rank` | integer \| null | 全球网站排名。 |
| `country_rank` | integer \| null | 在主要国家的排名。 |
| `category_rank` | integer \| null | 类目排名。 |
| `monthly_visits` | integer \| null | snapshot_date 所在月份的估算访问量。 |
| `bounce_rate` | number \| null | 只看一页就离开的访问占比，0 到 1。 |
| `pages_per_visit` | number \| null | 每次访问浏览的页数。 |
| `avg_visit_seconds` | integer \| null | 平均访问时长（秒）。 |
| `top_countries` | object \| null | 各国家（ISO 代码）的访问占比，0 到 1，由多到少。 |
| `traffic_sources` | object \| null | 各来源的访问占比（直接、搜索、社交、外链、邮件、付费），按平台给出的。 |
| `top_keywords` | string[] \| null | 带来访问的搜索关键词，由多到少。 |
| `competitors` | string[] \| null | 相似网站（域名）。 |
| `audience` | object \| null | 访客的性别、年龄分布，以及他们还常访问的网站、话题和类目；仅访客画像接口给出。 |
| `snapshot_date` | string \| null | 估算所属月份（ISO 日期）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/similarweb/sites/competitors/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'domain=notion.so'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/similarweb/sites/competitors/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"domain": "notion.so"},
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
const url = new URL('https://api.okdata.online/v1/similarweb/sites/competitors/list');
url.searchParams.set('domain', "notion.so");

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
    "capability": "similarweb.sites.competitors.list",
    "domain": "notion.so"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「相似网站」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "notion.so",
        "url": "https://www.similarweb.com/website/notion.so",
        "category": "computers_electronics_and_technology/programming_and_developer_software",
        "global_rank": 152,
        "country_rank": 130,
        "category_rank": 9,
        "monthly_visits": 158000000,
        "bounce_rate": 0.41,
        "pages_per_visit": 4.2,
        "avg_visit_seconds": 348,
        "top_countries": {
          "US": 0.31,
          "IN": 0.08
        },
        "traffic_sources": {
          "direct": 0.54,
          "search": 0.33
        },
        "top_keywords": [
          "notion",
          "notion ai"
        ],
        "competitors": [
          "evernote.com",
          "coda.io"
        ],
        "audience": {
          "male_share": 0.43,
          "female_share": 0.57
        },
        "snapshot_date": "2026-10-01T00:00:00Z"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.competitors.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### 相似网站接口多少钱？

每次调用 $0.0035，返回一页，约 20 条结果。抓 1,000 条结果大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Similarweb账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Similarweb上的公开数据，不会用到你自己的Similarweb账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Similarweb不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Similarweb的其他接口

- [网站流量](https://okdata.online/zh/apis/similarweb/sites/get/)：$0.0035/次
- [网站访客画像](https://okdata.online/zh/apis/similarweb/sites/audience/get/)：$0.0035/次
