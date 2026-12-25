Canonical page: https://okdata.online/guides/google-ads-transparency-advertiser-ads/

# How to list a brand's ads in the Google Ads Transparency Center

> Find a brand's advertiser ID in the Google Ads Transparency Center, then page through its Search, YouTube and Display ads: id vs domain, format and country filters, code and cost.

Find the advertiser with Google Ads Transparency advertiser search, then page through its ads with Google advertiser ads. The worked example is 5 calls and costs $0.025; a call that reaches the platform is charged even when it comes back empty, not found or failed.

Updated 2026-11-12

The job: you want to see what one brand runs on Google, across Search, YouTube, Display, Shopping, Maps and Play, and when each ad was live. The Transparency Center shows this one ad at a time. Turn the brand's name into Google's advertiser ID, then list its ads page by page. You end with a table of ads, each with its format, preview image, first and last time shown and a link back to the Transparency Center.

No Google account or Ads login is involved. Each call is an HTTPS request with your key.

## Step by step

### Step 1: find the advertiser ID

Call [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/) with the brand in `query` and, optionally, `country` (an ISO code, `US` by default). One call returns up to 10 matching advertisers for $0.005, each with:

- `id`: the advertiser ID, `AR` followed by 20 digits.
- `name`: the name Google verified. This is often the legal entity that pays, not the brand you know.
- `region`: the country it is registered in.
- `ads`: the Transparency Center's estimate of how many ads it has.

```bash
curl -G "https://api.okdata.online/v1/google/search/advertisers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=Kettle & Pine' \
  -d country=US
```

Several rows with the same name are common: one name can appear under several advertiser IDs, registered in different regions or belonging to unrelated companies. Pick the row whose `region` and `ads` estimate fit, and open its `url` once to check you have the right one. There is no second page; refine the query instead.

### Step 2: list the ads

Call [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/) with either `id` (from step 1) or `domain` (the brand's website, such as `kettleandpine.com`). Give one, not both; both or neither is `invalid_params`, which is not charged.

- **`id`** returns the ads of that one verified advertiser.
- **`domain`** skips step 1 and returns ads that point at the website. That can include other advertisers, such as resellers or agencies promoting the same site, so check `advertiser.name` on each row.

Two filters narrow the list: `country` (only ads shown in that country; anywhere when left out) and `format` (`all` by default, or `text`, `image`, `video`). One call returns up to 40 ads for $0.005. Each ad has `id` (the creative ID, `CR` followed by 20 digits), `url`, `advertiser` (`id` and `name`), `format`, the preview in `images`, `first_shown_at` and `last_shown_at`.

```bash
curl -G "https://api.okdata.online/v1/google/list/advertiser_ads" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=AR09284716350029384715 -d country=US -d format=video
```

For the next page, send `page.next_cursor` back as `cursor`, unchanged, until `page.has_more` is `false`.

### Step 3: in Python

```python
import collections
import csv
import os
import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
MAX_PAGES = 4  # each page is one call


def get(path, **params):
    body = requests.get(API + path, headers=HEADERS, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")
    return body


found = get("/v1/google/search/advertisers", query="Kettle & Pine", country="US")["data"]["items"]
advertiser = max(found, key=lambda a: a["ads"] or 0)  # check this pick by hand the first time

ads, cursor = [], None
for _ in range(MAX_PAGES):
    body = get("/v1/google/list/advertiser_ads", id=advertiser["id"], country="US", format="video", **({"cursor": cursor} if cursor else {}))
    ads += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]

with open("google_ads.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f)
    out.writerow(["creative_id", "advertiser", "format", "first_shown", "last_shown", "preview", "url"])
    for a in ads:
        out.writerow([a["id"], a["advertiser"]["name"], a["format"], a["first_shown_at"], a["last_shown_at"], (a["images"] or [""])[0], a["url"]])

by_month = collections.Counter((a["first_shown_at"] or "")[:7] for a in ads)
print(advertiser["name"], len(ads), "ads;", "new per month:", sorted(by_month.items()))
```

## Good to know

- **What the list leaves out.** Title, landing page, call to action, placements, video files, active flag and reach are null and named in `meta.unavailable`. `text` is usually empty: many ads, text ads included, are shown only as a rendered preview, so the copy sits inside the preview image. A vision model or OCR over `images` reads it back.
- **No preview for some ads.** `images` can be null when the Transparency Center has no preview for a creative.
- **No spend or impressions** for commercial ads; the Transparency Center does not publish them.
- **No network filter.** There is no filter for Search, YouTube or Display. Text ads are mostly Search ads and video ads mostly YouTube, so `format` is the closest proxy.
- **Extras.** `view=full` adds `ext.domain`, the website an ad was matched to.
- **Repeat a request without paying twice.** Send an `Idempotency-Key` header with each call; the same request with the same key within 24 hours returns the stored answer and no new charge. A retry after the platform failed is a new call and is charged again.

For the full export with every gap explained, see [exporting a competitor's ads from the Transparency Center](https://okdata.online/answers/export-google-ads-transparency-center/). To follow the same brand on Meta and TikTok as well, see [competitor ads on three libraries](https://okdata.online/answers/competitor-ads-meta-google-tiktok/).

## What the example costs

One advertiser search for a cookware brand, then four pages of its video ads shown in the US

| Endpoint | Calls | Price | Subtotal |
|---|---|---|---|
| [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/) | 1 | $0.005 | $0.005 |
| [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/) | 4 | $0.005 | $0.02 |
| Total | 5 |  | $0.025 |

Prices in force when this page was built. A call that reached the platform is charged even when it comes back empty or fails.

## In your AI (MCP)

Connect the MCP server once, then say what you want. The agent finds these endpoints, reads their prices and calls them on your balance.

Say: Find the Google Ads Transparency Center advertiser for the brand Kettle & Pine in the US, then list four pages of its video ads shown in the US with format, first and last time shown and preview image. Which months had the most new ads?

```json
{
  "endpoint": "google.advertisers.search",
  "params": {
    "query": "Stanley"
  },
  "idempotency_key": "<a new UUID>"
}
```

MCP: `https://api.okdata.online/mcp`

## Endpoints in this guide

- [Google Ads Transparency advertiser search](https://okdata.online/apis/google/advertisers/search/) `google.search.advertisers`: $0.005 per call · about 10 advertisers per page
- [Google advertiser ads](https://okdata.online/apis/google/advertisers/ads/list/) `google.list.advertiser_ads`: $0.005 per call · about 40 ads per page

## More about Google

- [Google API](https://okdata.online/apis/google/)
- [How do I see all the ads a competitor is running on Meta, Google and TikTok?](https://okdata.online/answers/competitor-ads-meta-google-tiktok/)
- [How do I export a competitor's ads from the Google Ads Transparency Center?](https://okdata.online/answers/export-google-ads-transparency-center/)
- [What is a Google Ads Transparency advertiser ID (AR…)?](https://okdata.online/answers/google-ads-advertiser-id/)
- [Is there a Google Trends API you can use without applying for the alpha?](https://okdata.online/answers/google-trends-api-search-interest/)
- [Advertiser ads API](https://okdata.online/roles/advertisers-ads-list/)
- [Advertiser search API](https://okdata.online/roles/advertisers-search/)
- [Google Trends trending now: today’s list](https://okdata.online/tools/hot-search/google-trends/us/)
