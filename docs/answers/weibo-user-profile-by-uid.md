Canonical page: https://okdata.online/answers/weibo-user-profile-by-uid/

# How do I get a Weibo user's follower count and profile from their UID?

> Look up a public Weibo account by its numeric UID: followers, following, post count, verification, bio and IP location. Price per account, batch code, gotchas.

**Short answer: **Send the numeric UID to okdata's Weibo account profile (/v1/weibo/get/user) and you get followers, following, post count, verification, name and bio for $0.0025 per account. Refreshing a list of 500 accounts costs $1.25; with view=full you also get the verification reason and the IP location shown on the profile.

An agency hands you a spreadsheet of 500 Weibo bloggers it worked with last year, with a UID for each, and the client wants current follower counts before renewing any deals. Opening 500 profiles by hand takes a day. With [Weibo account profile](/apis/weibo/users/get/) it is a loop that finishes in a few minutes and leaves you a clean CSV.

## What comes back

| Field | Meaning |
|---|---|
| `name`, `bio` | Display name and bio |
| `followers`, `following` | Follower and following counts as Weibo reports them |
| `posts` | Number of posts on the account |
| `verified` | Whether the account carries a verification badge |
| `ext.verified_reason` | The verification text, such as a job title or company (with `view=full`) |
| `ext.ip_location` | The IP location Weibo shows on the profile (with `view=full`) |
| `ext.location`, `ext.gender` | Location and gender as set on the profile (with `view=full`) |

Total likes received is not available and comes back null, listed in `meta.unavailable`.

## Finding the UID

The endpoint takes the numeric UID only, not a link or a nickname. On a profile URL like `weibo.com/u/1234567890` the number is the UID. Accounts with a custom address need one more step: search a post of theirs with [Weibo post search](/apis/weibo/posts/search/) and read `author.id`.

## Cost

| Accounts | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.0025 |
| 50 | 50 | $0.125 |
| 500, refreshed monthly for a year | 6,000 | $15.00 |

Deleted or banned accounts return `not_found`, which is still charged as one call.

## Batch lookup

```python
import csv, os, requests

URL = "https://api.okdata.online/v1/weibo/get/user"
KEY = os.environ["OKDATA_API_KEY"]
MONTH = "2026-11"

with open("uids.txt") as f, open("profiles.csv", "w", newline="", encoding="utf-8") as out:
    w = csv.writer(out)
    w.writerow(["uid", "name", "followers", "following", "posts", "verified", "reason", "ip"])
    for uid in (line.strip() for line in f if line.strip()):
        r = requests.get(URL, params={"id": uid, "view": "full"}, timeout=30, headers={
            "Authorization": f"Bearer {KEY}",
            "Idempotency-Key": f"wb-profile-{uid}-{MONTH}",
        }).json()
        if r["code"] != "ok":
            w.writerow([uid, r["code"]]); continue
        a = r["data"]["item"]
        w.writerow([uid, a["name"], a["followers"], a["following"], a["posts"],
                    a["verified"], a["ext"].get("verified_reason"), a["ext"].get("ip_location")])
```

The idempotency key includes the month, so rerunning the script after a crash replays finished accounts for free.

## Gotchas

- A blogger's recent posts come from [Weibo account posts](/apis/weibo/users/posts/list/) with the same user ID, newest first, $0.0025 a page. Long posts are cut short there; `ext.text_truncated` marks them.
- Follower counts include inactive and bought followers. Compare them with the likes and reposts on the blogger's posts before you pay for reach.
- Only public profile data is returned; nothing behind a login.

## Other options

Weibo's own advertising platform shows audience demographics for bloggers who take paid posts, which this endpoint cannot. Agency databases do the same for a subscription. For fewer than 20 accounts, opening the profiles is quicker than writing code. For the larger workflow of finding and vetting bloggers, see [creator discovery](/solutions/creator-discovery/).

## Endpoints used

- [Weibo account profile](https://okdata.online/apis/weibo/users/get/) `weibo.users.get`: $0.0025 per call
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/) `weibo.users.posts.list`: $0.0025 per call · about 20 posts per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I find Weibo bloggers (KOLs) in a niche?](https://okdata.online/answers/weibo-find-kols-in-niche/)
- [How do I monitor Weibo for new posts mentioning my brand?](https://okdata.online/answers/weibo-keyword-monitoring/)
- [How do I export Weibo search results to Excel?](https://okdata.online/answers/weibo-search-export-excel/)
- [How can I search Weibo posts by keyword without a login cookie?](https://okdata.online/answers/weibo-search-without-cookie/)
- [How do I get IP location (IP属地) data from Weibo posts and Bilibili comments?](https://okdata.online/answers/weibo-bilibili-ip-location-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/dataabc/weibo-crawler/issues/20
- https://github.com/dataabc/weibo-crawler/issues/222

Updated 2026-12-12
