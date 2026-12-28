Canonical page: https://okdata.online/answers/find-wechat-official-accounts-by-topic/

# How do I find WeChat Official Accounts in a niche to advertise with?

> Build a shortlist of WeChat Official Accounts in a niche: search by keyword, compare headline reads and posting rate, then check recent articles. Cost and code.

**Short answer: **Search a few niche keywords with okdata's Official Account search, which returns up to 10 accounts per call with average headline reads and posting rate (view=full), charged $0.064 per account returned. Then read the last 10 articles of your shortlist with article history at $0.028 per account; the list usually has no reads, so each article's reads cost $0.045 more with article stats. Five keywords and 15 shortlisted accounts cost at most $3.62, or $10.37 with the reads of all 150 articles.

A camping gear brand has a budget for six Official Account placements and needs a list of accounts its buyers actually read. The first pass is a keyword search: [Official Account search](/apis/wechat_mp/accounts/search/) with words like 露营, 户外装备 or 徒步 returns matching accounts, and with `view=full` each comes with the numbers you sort on, average headline reads, average likes, articles per week and the last time it published. The second pass reads what the best candidates actually publish, through [article history](/apis/wechat_mp/accounts/articles/list/), and checks how those articles did with [article stats](/apis/wechat_mp/articles/metrics/).

## Step by step

1. **Cast the net.** Search four to six keywords, including the words your customers use rather than your category name. Different phrasings surface different accounts.
2. **Sort and cut.** Drop accounts that haven't published in a month. Sort the rest by `ext.avg_top_read`. Check `ext.owner` to spot accounts run by your competitors or by media companies that sell bundles.
3. **Read before you pay.** For the top 15, pull the last 10 articles. Look at what goes in the headline slot and whether they have run ads for brands like yours. The list usually comes without reads, so to see how reads hold up from piece to piece, run each article link through article stats; headlines only is often enough.

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(word):
    body = requests.get(API + "/v1/wechat_mp/search/accounts", headers=H, timeout=60,
                        params={"query": word, "view": "full"}).json()
    return body["data"]["items"] if body["code"] == "ok" else []

found = {}
for word in ["露营", "户外装备", "徒步"]:
    for acc in search(word):
        found[acc["id"]] = acc  # the same account can match several words

ranked = sorted(found.values(), key=lambda a: a.get("ext", {}).get("avg_top_read") or 0, reverse=True)
for a in ranked[:15]:
    e = a.get("ext", {})
    print(a["name"], a["id"], e.get("avg_top_read"), e.get("articles_per_week"), e.get("last_published_at"))
```

## Cost

| Step | Calls | Cost, at most |
|---|---|---|
| 5 keyword searches, a full page each | 5 | $3.20 |
| Last 10 articles of 15 shortlisted accounts | 15 | $0.42 |
| Search and lists | 20 | $3.62 |
| Reads of those 150 articles | 150 | $6.75 |
| All of it | 170 | $10.37 |

Search is charged per account returned, so a narrow keyword that returns four accounts costs less than a broad one that fills the page. Further pages of the same keyword are separate calls.

## What the search won't tell you

- It finds accounts, not articles. An account that wrote one great camping piece but is mainly about cars won't show up for 露营.
- Follower numbers in the results are third-party estimates. Headline reads are the better guide; see [how to check follower counts](/answers/wechat-official-account-follower-count/).
- Prices, audience demographics and past ad clients are not in any public data. You get those by asking.

## Other routes

WeChat's own search in the app (搜一搜) is free and good for a quick look at ten accounts. The official advertising marketplace for Official Account placements lists accounts that accept ads, with backend-verified data and set prices, which makes it the safer channel once you are ready to book. Agencies that specialise in WeChat placements keep their own lists. Use the API when you want a wide, sortable first list fast; the [creator discovery](/solutions/creator-discovery/) guide covers the same job on Xiaohongshu, Douyin and Bilibili.

## Endpoints used

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [we-mp-rss keeps asking me to rescan the QR code. How do I keep a WeChat feed running?](https://okdata.online/answers/wechat-mp-login-expired-keep-feed-running/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.woshipm.com/marketing/3252699.html
- https://github.com/rachelos/we-mp-rss/issues/36

Updated 2026-11-12
