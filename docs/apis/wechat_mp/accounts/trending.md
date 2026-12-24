# WeChat accounts by headline read growth API

> Official Accounts ranked by how much the reads of their headline articles grew from one week to the next, by category, 20 a page, up to 100: the original ID (gh_…), name and category, and in ext this week's and last week's headline reads, the growth and the growth in percent. A week runs Monday to Sunday; each Monday at 16:30 China time brings the week before. The latest week by default.

Canonical page: https://okdata.online/apis/wechat_mp/accounts/trending/

- **Endpoint**: `GET /v1/wechat_mp/trending/accounts`
- **ID**: `wechat_mp.trending.accounts`
- **Price**: $0.012 per call · about 20 accounts per page
- **Returns**: a page of about 20 accounts (`data.items`, Account objects)
- **Status**: preview
- **Good for**: Creator discovery, Trend research

## Price

One call costs $0.012 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: 全部 / 人文资讯 / 知识百科 / 健康养生 / 时尚潮流 / 美食餐饮 / 乐活生活 / 旅游出行 / 搞笑幽默 / 情感心理 / 体育娱乐 / 美容美体 / 文摘精选 / 民生资讯 / 财富理财 / 科技数码 / 创投商业 / 汽车交通 / 房产楼市 / 职场发展 / 教育考试 / 学术研究 / 企业品牌 / 时事新闻 | no | `全部` | The category in Chinese; 全部 (all) by default. |
| `sort` | string: growth / growth_rate / reads / reads_before | no | `growth` | Order by the growth (the default), the growth in percent, this week's headline reads or last week's. |
| `date` | string | no |  | Any day of the week wanted, YYYY-MM-DD; the latest week when left out or not out yet (Mondays at 16:30 China time). (e.g. `2026-12-20`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Account](https://okdata.online/docs/objects/account/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/wechat_mp/trending/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/trending/accounts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/wechat_mp/trending/accounts');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "wechat_mp.trending.accounts"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use WeChat accounts by headline read growth and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "MzA5NTI3MjIwMA==",
        "url": "https://mp.weixin.qq.com/mp/profile_ext?__biz=MzA5NTI3MjIwMA==",
        "username": "chuhai_growth",
        "name": "出海增长笔记",
        "bio": "写给出海团队的增长复盘。",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "verified": true,
        "followers": null,
        "following": null,
        "posts": 486,
        "likes": null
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
    "capability": "wechat_mp.trending.accounts",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the WeChat accounts by headline read growth API cost?

One call costs $0.012 and returns one page of about 20 accounts. Collecting 1,000 accounts takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a WeChat Official Accounts account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from WeChat Official Accounts; nothing is fetched with your own WeChat Official Accounts account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if WeChat Official Accounts does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More WeChat Official Accounts endpoints

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/): $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/): $0.022 per call · about 10 articles per page
- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/): $0.022 per call
- [Official Account profile](https://okdata.online/apis/wechat_mp/accounts/get/): $0.022 per call
- [Official Account article comments](https://okdata.online/apis/wechat_mp/articles/comments/list/): $0.035 per call · about 20 comments per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/): $0.035 per call
- [Official Account comment replies](https://okdata.online/apis/wechat_mp/comments/replies/list/): $0.035 per call · about 3 comments per page
- [Official Account owner](https://okdata.online/apis/wechat_mp/accounts/owner/get/): $0.19 per call
- [Huxuan Official Account search](https://okdata.online/apis/wechat_mp/huxuan/creators/search/): $0.19 per call · about 30 creators per page
- [Huxuan Official Account profile](https://okdata.online/apis/wechat_mp/huxuan/creators/get/): $0.095 per call
- [Huxuan Official Account articles](https://okdata.online/apis/wechat_mp/huxuan/creators/articles/list/): $0.19 per call · about 20 articles per page
- [Huxuan Official Account article](https://okdata.online/apis/wechat_mp/huxuan/articles/get/): $0.095 per call
- [Official Account article with stats](https://okdata.online/apis/wechat_mp/articles/full/get/): $0.075 per call
- [WeChat popular articles](https://okdata.online/apis/wechat_mp/articles/trending/): $0.075 per call · about 50 articles per page
- [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/): $0.38 per call
- [WeChat breakout articles from small accounts](https://okdata.online/apis/wechat_mp/articles/breakouts/list/): $0.075 per call · about 50 posts per page
- [WeChat 100k+ and original hit articles](https://okdata.online/apis/wechat_mp/articles/top/list/): $0.012 per call · about 50 posts per page
- [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/): $0.009 per call · about 20 articles per page
