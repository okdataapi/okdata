# Weibo AI search related questions API

> The follow-up questions Weibo's AI search suggests for a word or a sentence, usually 3, in its order, each with its search link (ext.url). The questions follow recent posts, so the same keyword can bring other ones later. Text Weibo cannot build questions from gives an empty list. The AI search answer itself is weibo.ai_answers.get.

Canonical page: https://okdata.online/apis/weibo/questions/related/

- **Endpoint**: `GET /v1/weibo/related/questions`
- **ID**: `weibo.related.questions`
- **Price**: $0.0025 per call · about 3 results per page
- **Returns**: a page of about 3 results (`data.items`, KeywordRelated objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.0025 and returns one page of about 3 results. Collecting 1,000 results takes about 334 calls, $0.835 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `keyword` | string | yes |  | A word or a sentence, 1 to 100 characters, such as a question about a product. (e.g. `手冲咖啡和美式咖啡有什么区别`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [KeywordRelated](https://okdata.online/docs/objects/keyword_related/).

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The related keyword. |
| `related_to` | string | The keyword asked about. |
| `relation` | string \| null | How it relates: searched together (query), appears together in content (posts), searched before (prior) or after (after), or suggested as you type (suggestion). |
| `rank` | integer \| null | Position among the keywords of the same relation, from 1. |
| `relevance` | number \| null | How closely it is related, 0 to 1. |
| `search_index` | integer \| null | Its search index (the platform's measure, not a count); null where the platform gives none. |
| `composite_index` | integer \| null | Its composite index (the platform's measure of attention, not a count). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/weibo/related/questions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'keyword=手冲咖啡和美式咖啡有什么区别'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/weibo/related/questions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"keyword": "手冲咖啡和美式咖啡有什么区别"},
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
const url = new URL('https://api.okdata.online/v1/weibo/related/questions');
url.searchParams.set('keyword', "手冲咖啡和美式咖啡有什么区别");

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
    "capability": "weibo.related.questions",
    "keyword": "手冲咖啡和美式咖啡有什么区别"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Weibo AI search related questions and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "keyword": null,
        "related_to": null,
        "relation": null,
        "rank": null,
        "relevance": null,
        "search_index": null,
        "composite_index": null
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
    "capability": "weibo.related.questions",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Weibo AI search related questions API cost?

One call costs $0.0025 and returns one page of about 3 results. Collecting 1,000 results takes about 334 calls, $0.835 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a Weibo account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Weibo; nothing is fetched with your own Weibo account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Weibo does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Weibo endpoints

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/): $0.0025 per call · about 10 posts per page
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/): $0.0025 per call · about 50 board entries per page
- [Weibo account profile](https://okdata.online/apis/weibo/users/get/): $0.0025 per call
- [Weibo post detail](https://okdata.online/apis/weibo/posts/get/): $0.0025 per call
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/): $0.0025 per call · about 20 comments per page
- [Weibo comment replies](https://okdata.online/apis/weibo/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/): $0.0025 per call · about 20 posts per page
- [Weibo account search](https://okdata.online/apis/weibo/users/search/): $0.0025 per call · about 20 accounts per page
- [Weibo account videos](https://okdata.online/apis/weibo/users/videos/list/): $0.0025 per call · about 20 videos per page
- [Weibo video transcript](https://okdata.online/apis/weibo/videos/transcript/get/): $0.06 per call
- [Weibo topic search](https://okdata.online/apis/weibo/topics/search/): $0.0025 per call · about 20 results per page
- [Weibo post reposts](https://okdata.online/apis/weibo/posts/reposts/list/): $0.0025 per call · about 20 posts per page
- [Weibo post search by date](https://okdata.online/apis/weibo/posts/timerange/search/): $0.0025 per call · about 10 posts per page
- [Weibo post video and image files](https://okdata.online/apis/weibo/posts/media/get/): $0.0025 per call
- [Weibo category boards](https://okdata.online/apis/weibo/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Weibo AI search answer](https://okdata.online/apis/weibo/ai_answers/get/): $0.0025 per call
- [Weibo search inside an account](https://okdata.online/apis/weibo/users/posts/search/): $0.0025 per call · about 48 posts per page
- [Weibo hot posts board](https://okdata.online/apis/weibo/posts/trending/): $0.0025 per call · about 20 posts per page
- [Weibo account articles](https://okdata.online/apis/weibo/users/articles/list/): $0.0025 per call · about 10 articles per page
- [A Weibo account's video collections](https://okdata.online/apis/weibo/users/collections/list/): $0.0025 per call · about 20 results per page
- [Videos in a Weibo collection](https://okdata.online/apis/weibo/collections/videos/list/): $0.0025 per call · about 20 videos per page
- [Weibo home feed](https://okdata.online/apis/weibo/home/posts/list/): $0.0025 per call · about 10 posts per page
- [Weibo's featured videos](https://okdata.online/apis/weibo/videos/featured/list/): $0.0025 per call · about 10 posts per page
- [Weibo searches related to a keyword](https://okdata.online/apis/weibo/keywords/related/): $0.0025 per call · about 50 results per page
- [Weibo picture search](https://okdata.online/apis/weibo/images/search/): $0.0025 per call · about 20 results per page
- [A Weibo account's photos](https://okdata.online/apis/weibo/users/photos/list/): $0.0025 per call · about 20 results per page
- [Weibo video search](https://okdata.online/apis/weibo/videos/search/): $0.0025 per call · about 10 videos per page
- [Weibo's video channels](https://okdata.online/apis/weibo/videos/channels/list/): $0.007 per call · about 95 results per page
- [Videos in a Weibo video channel](https://okdata.online/apis/weibo/channels/videos/list/): $0.0025 per call · about 20 videos per page
- [A Weibo account's audio posts](https://okdata.online/apis/weibo/users/audios/list/): $0.0025 per call · about 20 posts per page
- [The super topic about a Weibo account](https://okdata.online/apis/weibo/users/super_topic/get/): $0.0025 per call
- [Weibo live rooms now](https://okdata.online/apis/weibo/live/rooms/list/): $0.06 per call · about 50 results per page
- [Weibo live room](https://okdata.online/apis/weibo/live/rooms/get/): $0.035 per call
- [Weibo article](https://okdata.online/apis/weibo/articles/get/): $0.035 per call
- [Weibo hot searches of today](https://okdata.online/apis/weibo/trends/today/list/): $0.0025 per call · about 50 board entries per page
- [Weibo hot search record](https://okdata.online/apis/weibo/trends/get/): $0.035 per call
- [Weibo's daily brief of hot searches](https://okdata.online/apis/weibo/trends/briefs/list/): $0.0025 per call · about 20 results per page
- [Weibo topic numbers](https://okdata.online/apis/weibo/topics/get/): $0.035 per call
- [Weibo topic over time](https://okdata.online/apis/weibo/topics/history/): $0.06 per call
- [Weibo keyword volume](https://okdata.online/apis/weibo/keywords/metrics/): $0.035 per call
- [Weibo keyword over time](https://okdata.online/apis/weibo/keywords/history/): $0.06 per call
- [A public figure's Weibo AI search index](https://okdata.online/apis/weibo/ai_search/index/history/): $0.012 per call
