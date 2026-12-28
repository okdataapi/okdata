# A Chinese bank's exchange rates API

> A Chinese bank's foreign exchange board: for each currency, the bank's buying (bid) and selling (ask) rates for transfers, the middle rate where the bank shows one, and the time, in yuan per 100 units of the currency. Cash buying and selling rates and the bank's conversion rate are ext.

Canonical page: https://okdata.online/apis/all/exchange_rates/list/

- **Endpoint**: `GET /v1/all/list/bank_exchange_rates`
- **ID**: `all.list.bank_exchange_rates`
- **Price**: $0.0025 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, Quote objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.0025 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string: boc / icbc / abchina / ccb / bankcomm / cmbchina / cebbank / spdb / cib / ecitic | no | `boc` | The bank: Bank of China (boc, the default), ICBC (icbc), Agricultural Bank (abchina), China Construction Bank (ccb), Bank of Communications (bankcomm), China Merchants Bank (cmbchina), China Everbright Bank (cebbank), SPDB (spdb), Industrial Bank (cib) or China CITIC Bank (ecitic). |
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
curl -G "https://api.okdata.online/v1/all/list/bank_exchange_rates" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=boc'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/bank_exchange_rates",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "boc"},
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
const url = new URL('https://api.okdata.online/v1/all/list/bank_exchange_rates');
url.searchParams.set('id', "boc");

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
    "capability": "all.list.bank_exchange_rates",
    "id": "boc"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A Chinese bank's exchange rates and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "AAPL",
        "rank": null,
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "type": "equity",
        "exchange": "NasdaqGS",
        "currency": "USD",
        "price": 272.41,
        "change": 3.12,
        "change_pct": 1.16,
        "bid": null,
        "ask": null,
        "volume": 48210400,
        "market_cap": 4048000000000,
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
    "capability": "all.list.bank_exchange_rates",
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

### How much does the A Chinese bank's exchange rates API cost?

One call costs $0.0025 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.05 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
