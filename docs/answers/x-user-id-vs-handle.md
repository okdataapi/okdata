Canonical page: https://okdata.online/answers/x-user-id-vs-handle/

# X user ID or @handle: which one should I store?

> An X user ID never changes; a handle can. Why to key accounts on the numeric ID, keep the handle as a label, and how to detect and repair a renamed account.

**Short answer: **Store the numeric user ID as the key and the @handle as a label. Handles are unique but can change; the ID does not. okdata X account profile looks accounts up by handle and returns the ID, for $0.0025, so keep both and check that the ID still matches on every refresh.

Every X account has two identifiers. The user ID is a number such as `2244994945` that X assigns once and never changes. The handle, the @name in the profile URL, is what people type and share, and the owner can change it whenever they like. X's own data dictionary describes usernames as "unique but subject to change". A tracker keyed on handles breaks quietly the day a brand rebrands.

## How they differ

| | User ID | Handle (username) |
|---|---|---|
| Example | `2244994945`, or 19 digits for newer accounts | `@TwitterDev` |
| Changes? | Never | Whenever the owner renames |
| Unique? | Yes | Yes, at any one time |
| Length | Short for old accounts; newer ones are 64-bit Snowflake IDs | Typically up to 15 characters |

Because newer user IDs are Snowflake IDs, they also encode roughly when the account was created; see [reading the time from an X ID](/answers/x-tweet-id-timestamp/).

## What to store

One row per account: `user_id` as the primary key, then `username`, `name` and the date you last saw that handle. Treat the handle as a display value that you refresh, never as the join key for posts, followers or campaigns.

## How okdata handles it

[X account profile](/apis/x/users/get/) and [X account posts](/apis/x/users/posts/list/) take `username`, with or without the @, and return `id` (the user ID) and `username` (the current handle). Every post from [X post detail](/apis/x/posts/get/) or search carries `author.id` and `author.username` too. There is no lookup by numeric user ID in the catalog, which is the reason to keep both.

When a handle goes stale, two things can happen. The lookup returns `not_found`, which is still charged as one call. Or the old handle has been taken by another account and you get a different profile, with a different `id`. Either way, read one of the account's posts you stored earlier with post detail: post IDs do not change, and `author.username` gives the current handle.

| Job | Calls | Cost |
|---|---|---|
| Resolve one handle to its ID | 1 | $0.0025 |
| Refresh 300 tracked accounts | 300 | $0.75 |
| Repair a renamed account via a known post | 1 | $0.0025 |

## Example

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    return requests.get(API + path, headers=H, params=params, timeout=60).json()

def refresh(row):
    """row = {"user_id": "...", "username": "...", "known_post_id": "..."}"""
    body = get("/v1/x/get/user", username=row["username"], fields="id,username,followers")
    if body["code"] == "ok" and body["data"]["item"]["id"] == row["user_id"]:
        return {**row, "followers": body["data"]["item"]["followers"]}
    post = get("/v1/x/get/post", id=row["known_post_id"], fields="author.id,author.username")
    if post["code"] == "ok" and post["data"]["item"]["author"]["id"] == row["user_id"]:
        return {**row, "username": post["data"]["item"]["author"]["username"], "renamed": True}
    return {**row, "status": "check by hand"}
```

## Limits

- A suspended or deleted account returns `not_found` from both routes; there is no way to read its current state.
- Keep IDs as strings. Newer user IDs exceed what a JavaScript number holds exactly.
- Display names (`name`) change even more often than handles and are not unique. Never match accounts on them.

For follower counts across a list of accounts, see [getting a Twitter account's follower count](/answers/x-follower-count-api/).

## Endpoints used

- [X account profile](https://okdata.online/apis/x/users/get/) `x.users.get`: $0.0025 per account · at most $0.25 per call
- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.users.posts.list`: $0.0025 per call · about 20 posts per page
- [X post detail](https://okdata.online/apis/x/posts/get/) `x.posts.get`: $0.0025 per call

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [twscrape says No active accounts and my X accounts keep getting locked. What now?](https://okdata.online/answers/twscrape-no-active-accounts/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [snscrape fails on Twitter with blocked (404). Is there a working replacement?](https://okdata.online/answers/snscrape-twitter-blocked-404/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [How do I track clip views on TikTok, YouTube Shorts, Instagram Reels and X to pay clippers per 1,000 views?](https://okdata.online/answers/clipper-payout-view-tracking/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)

## Sources

- [X API data dictionary: user id and username](https://docs.x.com/x-api/fundamentals/data-dictionary) (read 2026-11-12)
- [X API docs: X IDs](https://docs.x.com/fundamentals/x-ids) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://devcommunity.x.com/t/durability-of-user-ids-and-detecting-username-changes/171310
- https://stackoverflow.com/questions/9165016
- https://stackoverflow.com/questions/11621677

Updated 2026-11-12
