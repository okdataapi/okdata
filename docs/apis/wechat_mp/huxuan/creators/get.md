# Huxuan Official Account profile API

> An Official Account as Tencent Huxuan shows advertisers: followers, categories, reading figures and rates.

Canonical page: https://okdata.online/apis/wechat_mp/huxuan/creators/get/

- **Endpoint**: `GET /v1/wechat_mp/huxuan/creators/get`
- **ID**: `wechat_mp.huxuan.creators.get`
- **Price**: $0.095 per call
- **Returns**: one Creator object (`data.item`)
- **Status**: preview
- **Good for**: Creator discovery

## Price

One call costs $0.095 and returns one creator. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The Huxuan Official Account ID: id in the Huxuan creator search results. (e.g. `wx53ae5982c506aaac`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Creator](https://okdata.online/docs/objects/creator/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The marketplace's creator ID; the other marketplace endpoints take it. |
| `url` | string | The creator's page on the marketplace. |
| `account_id` | string \| null | The creator's own account ID on the platform, where the marketplace gives it: on Douyin the sec_uid (MS4w…) that douyin.users.get takes, on Xiaohongshu the user ID. |
| `username` | string \| null | Handle on the platform, where given. |
| `name` | string | Display name. |
| `avatar_url` | string \| null | Avatar image URL. |
| `location` | string \| null | Where the creator says they are. |
| `gender` | string \| null | The creator's gender as the marketplace lists it. |
| `followers` | integer \| null | Followers. |
| `categories` | string[] \| null | Content categories in the marketplace’s own words. |
| `engagement_rate` | number \| null | Interactions per view of recent posts, 0 to 1 (0.038 is 3.8%). |
| `median_views` | integer \| null | Median views or reads of recent everyday posts. |
| `median_engagements` | integer \| null | Median interactions (likes, comments, saves, shares) of recent everyday posts. |
| `rates` | Rate[] \| null | Published rates for sponsored work; null when the marketplace hides them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/huxuan/creators/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=wx53ae5982c506aaac'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/huxuan/creators/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "wx53ae5982c506aaac"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["name"], row["followers"], row["engagement_rate"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/wechat_mp/huxuan/creators/get');
url.searchParams.set('id', "wx53ae5982c506aaac");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.name, row.followers, row.engagement_rate);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "wechat_mp.huxuan.creators.get",
    "id": "wx53ae5982c506aaac"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Huxuan Official Account profile and shortlist ten creators with the best engagement for the money, with their rates.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "7283826197740388415",
      "url": "https://www.xingtu.cn/ad/creator/author-homepage/douyin-video/7283826197740388415",
      "account_id": "MS4wLjABAAAADCLMXvMISjsdNz2uITW-Jhir0LZCy31nBIgahVn-yIc",
      "username": "shaka521",
      "name": "二许趣野营",
      "avatar_url": "https://cdn.example.com/avatar/creator.jpg",
      "location": "天津",
      "gender": "male",
      "followers": 103008,
      "categories": [
        "户外运动",
        "户外露营"
      ],
      "engagement_rate": 0.0384,
      "median_views": 15231,
      "median_engagements": 1601,
      "rates": [
        {
          "type": "integrated_video",
          "name": "植入视频",
          "price": 6800,
          "currency": "CNY",
          "available": true,
          "settlement": "固定价格"
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.huxuan.creators.get",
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

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Huxuan Official Account profile API cost?

One call costs $0.095 and returns one creator. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Huxuan Official Account articles](https://okdata.online/apis/wechat_mp/huxuan/creators/articles/list/): $0.19 per call · about 20 articles per page
- [Huxuan Official Account article](https://okdata.online/apis/wechat_mp/huxuan/articles/get/): $0.095 per call
- [Official Account article with stats](https://okdata.online/apis/wechat_mp/articles/full/get/): $0.075 per call
- [WeChat popular articles](https://okdata.online/apis/wechat_mp/articles/trending/): $0.075 per call · about 50 articles per page
- [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/): $0.38 per call
- [WeChat breakout articles from small accounts](https://okdata.online/apis/wechat_mp/articles/breakouts/list/): $0.075 per call · about 50 posts per page
- [WeChat 100k+ and original hit articles](https://okdata.online/apis/wechat_mp/articles/top/list/): $0.012 per call · about 50 posts per page
- [WeChat accounts by headline read growth](https://okdata.online/apis/wechat_mp/accounts/trending/): $0.012 per call · about 20 accounts per page
- [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/): $0.009 per call · about 20 articles per page
