Canonical page: https://okdata.online/answers/tiktok-research-api-alternative/

# TikTok's Research API is only for academics. What can a company use instead?

> TikTok's Research API is limited to approved non-profit academics. How a company can read public TikTok videos, comments and profiles instead, and what it costs.

**Short answer: **A company that cannot get TikTok Research API access can read the same kind of public data through okdata with just an API key: video search at $0.0025 a page of about 30 videos, video detail at $0.0025, account profiles at $0.0025, and comments at $0.0025 a page. There is no application, no university affiliation and no review queue.

A typical story: a consumer brand's insights team fills in TikTok's Research API form, then reads the eligibility rules properly. The API is for researchers at academic institutions in the US, the EEA, the UK, Canada or Switzerland, EU not-for-profit research bodies, and Brazilian academic or not-for-profit groups studying youth online safety, and each project is reviewed. A company does not qualify, and an agency working for one does not either. What the team actually wanted was modest: the videos people post about their category, the comments under them, and the size of the creators involved. All of that is public, and you can get it without the Research API.

## The four calls that cover most company work

| What you want | Endpoint | Price |
|---|---|---|
| Videos for a keyword | [TikTok video search](/apis/tiktok/videos/search/) | $0.0025 per page of about 30 |
| Stats for one video, by ID or link | [TikTok video detail](/apis/tiktok/videos/get/) | $0.0025 |
| Comments on a video | [TikTok video comments](/apis/tiktok/videos/comments/list/) | $0.0025 per page of about 50 |
| Followers, likes and video count of an account | [TikTok account profile](/apis/tiktok/users/get/) | $0.0025 |

A monthly category scan of 20 keywords at 5 pages each, the comments on the 30 biggest videos (4 pages each) and 100 creator profiles comes to $0.80. Billing is per call; there is no plan or minimum, and new accounts usually get $0.20 of trial credit.

## A first run in Python

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

videos = get("tiktok/videos/search", query="protein bar", sort="most_liked")["items"]
creators = {v["author"]["username"] for v in videos if v["author"]["username"]}
for handle in sorted(creators)[:10]:
    p = get("tiktok/users/get", username=handle)["item"]
    print(handle, p["followers"], p["likes"], p["posts"])
```

## What the Research API gives that this does not

Be honest with yourself about the gaps before you choose:

- The Research API lets approved researchers query by date range and region. Here, search has neither; you filter on `published_at` after the fact.
- There are no follower lists, reply threads or full profile video lists in this catalog.
- Data is what TikTok shows publicly right now. Private accounts and deleted videos return `not_found`.

## When to go another way

If you are an eligible academic, apply to the [Research API](https://developers.tiktok.com/doc/about-research-api/) first: it is free and designed for studies. If you need data about your own account or ads, TikTok's own business tools and the Display API (for users who authorize your app) are the right source. For the company use case above, the [competitor monitoring](/solutions/competitor-monitoring/) page walks through a full weekly run.

Who qualifies for the Research API and its daily limits, from TikTok's own pages, are on [TikTok Research API access](/answers/tiktok-research-api-access/); what 1,000 videos or comments cost by each route is on [the TikTok per-1,000 page](/answers/tiktok-api-cost-per-1000/).

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.users.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [Can the TikTok Display API read other people's videos or comments?](https://okdata.online/answers/tiktok-display-api-other-accounts/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/78731820
- https://kinit.sk/when-research-apis-close-the-door/
- https://cybersecurityfordemocracy.org/issues-with-the-tiktok-research-api

Updated 2026-12-18
