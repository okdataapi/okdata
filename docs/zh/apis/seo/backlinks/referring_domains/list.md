# 链接到网站的域名 API

> 链接到某个域名、子域名或单个页面的域名，每页 100 个，权重高的在前：每个域名给出的外链数、权重和垃圾度估算，以及最早发现链接的时间。

网页版：https://okdata.online/zh/apis/seo/backlinks/referring_domains/list/

- **接口**：`GET /v1/seo/list/referring_domains`
- **ID**：`seo.list.referring_domains`
- **价格**：$0.095/次 · 每页约 100 条结果
- **返回**：一页约 100 条结果（`data.items`，LinkProfile 对象）
- **状态**：预览
- **适合**：竞品监控、内容调研

## 价格

每次调用 $0.095，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.95。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `domain` | string | 否 |  | 域名或子域名，如 python.org、docs.python.org（会去掉 https://、www. 和路径）。domain 和 url 二选一。（例：`python.org`） |
| `url` | string | 否 |  | 单个页面的完整链接，只查这个页面。domain 和 url 二选一。（例：`https://www.python.org/downloads/`） |
| `status` | string: live / lost / all | 否 | `live` | live（默认）：最近一次检查还在的链接；lost：之后消失的链接；all：两者都要。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [LinkProfile](https://okdata.online/zh/docs/objects/link_profile/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `target` | string | 这组数字对应的对象：所查的网站或页面、它的某个页面、某个引用域名、某段锚文本（没有文字的链接为 ""）或某个竞争域名。 |
| `date` | string \| null | 按月历史里为该月最后一天（YYYY-MM-DD）；其他情况为 null。 |
| `backlinks` | integer \| null | 指向它的外链数。 |
| `referring_domains` | integer \| null | 链接到它的域名数。 |
| `referring_pages` | integer \| null | 链接到它的页面数。 |
| `broken_backlinks` | integer \| null | 指向已失效页面的外链数。 |
| `rank` | integer \| null | 权重估算，0 到 100。 |
| `spam_score` | integer \| null | 外链的垃圾度估算，0 到 100。 |
| `first_seen` | string \| null | 首次发现指向它的链接的时间（ISO）。 |
| `lost_at` | string \| null | 链接全部消失时为最后一次看到的时间（ISO）；仍有链接时为 null。 |
| `new_backlinks` | integer \| null | 按月历史里为当月新增的外链数；其他情况为 null。 |
| `lost_backlinks` | integer \| null | 按月历史里为当月丢失的外链数；其他情况为 null。 |
| `new_referring_domains` | integer \| null | 按月历史里为当月新增的引用域名数；其他情况为 null。 |
| `lost_referring_domains` | integer \| null | 按月历史里为当月丢失的引用域名数；其他情况为 null。 |
| `shared_referring_domains` | integer \| null | 竞争域名与所查网站共有的引用域名数；其他情况为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/seo/list/referring_domains" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'domain=python.org'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/seo/list/referring_domains",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"domain": "python.org"},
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
const url = new URL('https://api.okdata.online/v1/seo/list/referring_domains');
url.searchParams.set('domain', "python.org");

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
    "capability": "seo.list.referring_domains",
    "domain": "python.org"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「链接到网站的域名」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "target": "python.org",
        "date": null,
        "backlinks": 147492201,
        "referring_domains": 169171,
        "referring_pages": 104363762,
        "broken_backlinks": 25301527,
        "rank": 87,
        "spam_score": 16,
        "first_seen": "2019-01-15T22:56:32Z",
        "lost_at": null,
        "new_backlinks": null,
        "lost_backlinks": null,
        "new_referring_domains": null,
        "lost_referring_domains": null,
        "shared_referring_domains": null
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
    "capability": "seo.list.referring_domains",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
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

### 链接到网站的域名接口多少钱？

每次调用 $0.095，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.95。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.095 的调用。

### 需要SEO 数据账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是SEO 数据上的公开数据，不会用到你自己的SEO 数据账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### SEO 数据不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## SEO 数据的其他接口

- [Google 关键词指标](https://okdata.online/zh/apis/seo/keywords/metrics/list/)：$0.38/次 · 每页约 100 条结果
- [Google 相关关键词](https://okdata.online/zh/apis/seo/keywords/related/)：$0.095/次 · 每页约 100 条结果
- [Google 关键词逐月搜索量](https://okdata.online/zh/apis/seo/keywords/volume/history/)：$0.38/次 · 每页约 100 条结果
- [域名的 Google 排名概况](https://okdata.online/zh/apis/seo/domains/get/)：$0.045/次
- [域名的搜索竞争对手](https://okdata.online/zh/apis/seo/domains/competitors/list/)：$0.095/次 · 每页约 100 条结果
- [域名有排名的关键词](https://okdata.online/zh/apis/seo/domains/keywords/list/)：$0.095/次 · 每页约 100 条结果
- [两个域名的共同关键词](https://okdata.online/zh/apis/seo/keywords/intersections/list/)：$0.095/次 · 每页约 100 条结果
- [网站外链概况](https://okdata.online/zh/apis/seo/backlinks/summary/get/)：$0.095/次
- [外链逐月历史](https://okdata.online/zh/apis/seo/backlinks/history/)：$0.12/次 · 每页约 100 条结果
- [外链锚文本](https://okdata.online/zh/apis/seo/backlinks/anchors/list/)：$0.095/次 · 每页约 100 条结果
- [网站外链最多的页面](https://okdata.online/zh/apis/seo/backlinks/pages/list/)：$0.095/次 · 每页约 100 条结果
- [外链竞争对手](https://okdata.online/zh/apis/seo/backlinks/competitors/list/)：$0.095/次 · 每页约 100 条结果
- [批量查外链数](https://okdata.online/zh/apis/seo/backlinks/counts/list/)：$0.24/次 · 每页约 1000 条结果
- [网站外链明细](https://okdata.online/zh/apis/seo/backlinks/list/)：$0.095/次 · 每页约 100 条结果
