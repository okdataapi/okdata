# Official Account owner API

> Who an Official Account is registered to, by its original ID: the company, body or person, its kind, registration number and country, the verification status, kind and date, when the account was registered, and the third-party services it has authorised.

Canonical page: https://okdata.online/apis/wechat_mp/accounts/owner/get/

- **Endpoint**: `GET /v1/wechat_mp/get/account_owner`
- **ID**: `wechat_mp.get.account_owner`
- **Price**: $0.19 per call
- **Returns**: one AccountOwner object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.19 and returns one account_owner. 1,000 lookups cost $190.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The account's original ID (gh_…); wechat.accounts.search or wechat_mp.accounts.search finds it by name. (e.g. `gh_363b924965e9`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [AccountOwner](https://okdata.online/docs/objects/account_owner/).

| Field | Type | Description |
|---|---|---|
| `name` | string \| null | The owner's name: a company's or body's full name, or a person's name. |
| `type` | string \| null | What the owner is. |
| `registration_id` | string \| null | Registration number (unified social credit code, licence or organisation code); null where none is given. |
| `country` | string \| null | Country or region, in the platform's words. |
| `verification` | string \| null | Verification state of the account. |
| `verification_type` | string \| null | Kind of verification, in the platform's words; null when not verified. |
| `verified_at` | string \| null | Date the verification was granted, as 00:00 UTC. |
| `account_id` | string | ID of the account asked about. |
| `account_created_at` | string \| null | Date the account was registered, as 00:00 UTC. |
| `authorized_services` | string[] \| null | Third-party services the account has authorised, in the platform's words. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/get/account_owner" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=gh_363b924965e9'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_mp/get/account_owner",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "gh_363b924965e9"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/wechat_mp/get/account_owner');
url.searchParams.set('id', "gh_363b924965e9");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "wechat_mp.get.account_owner",
    "id": "gh_363b924965e9"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Official Account owner and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "name": null,
      "type": null,
      "registration_id": null,
      "country": null,
      "verification": null,
      "verification_type": null,
      "verified_at": null,
      "account_id": null,
      "account_created_at": null,
      "authorized_services": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_mp.get.account_owner",
    "result_status": "complete",
    "billing": {
      "amount": "0.19",
      "currency": "USD",
      "balance_after": "9.81"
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

### How much does the Official Account owner API cost?

One call costs $0.19 and returns one account_owner. 1,000 lookups cost $190.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Huxuan Official Account search](https://okdata.online/apis/wechat_mp/huxuan/creators/search/): $0.19 per call · about 30 creators per page
- [Huxuan Official Account profile](https://okdata.online/apis/wechat_mp/huxuan/creators/get/): $0.095 per call
- [Huxuan Official Account articles](https://okdata.online/apis/wechat_mp/huxuan/creators/articles/list/): $0.19 per call · about 20 articles per page
- [Huxuan Official Account article](https://okdata.online/apis/wechat_mp/huxuan/articles/get/): $0.095 per call
- [Official Account article with stats](https://okdata.online/apis/wechat_mp/articles/full/get/): $0.075 per call
- [WeChat popular articles](https://okdata.online/apis/wechat_mp/articles/trending/): $0.075 per call · about 50 articles per page
- [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/): $0.38 per call
- [WeChat breakout articles from small accounts](https://okdata.online/apis/wechat_mp/articles/breakouts/list/): $0.075 per call · about 50 posts per page
- [WeChat 100k+ and original hit articles](https://okdata.online/apis/wechat_mp/articles/top/list/): $0.012 per call · about 50 posts per page
- [WeChat accounts by headline read growth](https://okdata.online/apis/wechat_mp/accounts/trending/): $0.012 per call · about 20 accounts per page
- [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/): $0.009 per call · about 20 articles per page
