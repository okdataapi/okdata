# Token rankings API

> The top 20 tokens by market value (the default), by value traded in the last 24 hours, or by 24-hour change among the top 250 by market value; all tokens or one category such as AI, DeFi, layer 1, layer 2, meme or stablecoins. Each token's symbol, name, price, 24-hour change in percent (change_pct), market value and 24-hour traded value (volume) in US dollars, with its 24-hour high and low, fully diluted value, supply and all-time high and low in ext where given.

Canonical page: https://okdata.online/apis/crypto/tokens/trending/

- **Endpoint**: `GET /v1/crypto/trending/tokens`
- **ID**: `crypto.trending.tokens`
- **Price**: $0.022 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Quote objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.022 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `sort` | string: market_cap / volume_24h / change_24h | no | `market_cap` | Market value (the default), value traded in the last 24 hours, or 24-hour change among the top 250 by market value. |
| `category` | string: ai / ai_agents / l1 / l2 / defi / meme / gaming / stablecoin / rwa / depin / lst / sol_eco / base_eco | no |  | Only one category: ai, ai_agents, l1 (layer 1), l2 (layer 2), defi, meme, gaming, stablecoin, rwa (real-world assets), depin, lst (liquid staking), sol_eco (Solana ecosystem) or base_eco (Base ecosystem); leave it out for all tokens. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Quote](https://okdata.online/docs/objects/quote/).

| Field | Type | Description |
|---|---|---|
| `id` | string \| null | What to pass to the platform's other endpoints: the ticker on Yahoo Finance; for a token, its id (bitcoin, usd-coin), where given. |
| `rank` | integer \| null | Position in a ranking or list, from 1; null for a lookup. |
| `symbol` | string | The ticker, contract or token symbol. |
| `name` | string \| null | The name: the company, fund or token; for an option contract, the underlying, expiry, strike and call or put. |
| `type` | string \| null | equity, etf, mutualfund, index, cryptocurrency…; call or put for an option contract. |
| `exchange` | string \| null | Where it trades, as the platform names it. |
| `currency` | string \| null | ISO 4217 currency code of the prices. |
| `price` | number \| null | The last price, in currency. |
| `change` | number \| null | Change since the previous close, in currency. |
| `change_pct` | number \| null | The same change in percent (1.5 is 1.5%). |
| `bid` | number \| null | The best bid, where given. |
| `ask` | number \| null | The best ask, where given. |
| `volume` | number \| null | Units traded today: shares or contracts; for a token, the value traded in the last 24 hours, in currency. |
| `market_cap` | number \| null | Market value, in currency. |
| `at` | string \| null | When the price is from, ISO 8601 in UTC, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/crypto/trending/tokens" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/crypto/trending/tokens",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/crypto/trending/tokens');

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
    "capability": "crypto.trending.tokens"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Token rankings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": null,
        "rank": 1,
        "symbol": "BTC",
        "name": "Bitcoin",
        "type": "cryptocurrency",
        "exchange": null,
        "currency": "USD",
        "price": 44898.94,
        "change": null,
        "change_pct": -2.3,
        "bid": null,
        "ask": null,
        "volume": 15391171313,
        "market_cap": 903363392747,
        "at": null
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
    "capability": "crypto.trending.tokens",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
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

### How much does the Token rankings API cost?

One call costs $0.022 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Crypto account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Crypto; nothing is fetched with your own Crypto account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Crypto does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Crypto endpoints

- [Token price](https://okdata.online/apis/crypto/quotes/get/): $0.0035 per call
- [Token price history](https://okdata.online/apis/crypto/prices/history/): $0.0035 per call · about 30 results per page
- [Token supply](https://okdata.online/apis/crypto/supply/get/): $0.022 per call
- [Token exchange listings](https://okdata.online/apis/crypto/listings/get/): $0.022 per call
- [Crypto news](https://okdata.online/apis/crypto/news/list/): $0.012 per call · about 20 results per page
- [Token supply history](https://okdata.online/apis/crypto/supply/history/): $0.022 per call · about 90 results per page
