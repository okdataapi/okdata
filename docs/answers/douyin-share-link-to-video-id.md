Canonical page: https://okdata.online/answers/douyin-share-link-to-video-id/

# How do I convert a Douyin share link (v.douyin.com) into a video ID and its data?

> Turn a Douyin v.douyin.com short link or share text into the numeric video ID (aweme_id) plus caption, likes, comments and author, with one API call per link.

**Short answer: **Send the link as url to the okdata Douyin video detail endpoint; v.douyin.com short links are resolved for you and the response carries the numeric video ID (aweme_id) along with caption, likes, comments, shares, saves and author, for $0.0025 per link. A batch of 500 links costs $1.25.

People share Douyin videos as a paragraph of text: "7.12 复制打开抖音，看看【某某的作品】… https://v.douyin.com/iAbCdEf/ …". Your sheet of creator submissions, customer tickets or competitor examples is full of these. To do anything with them, comments, metrics, tracking, you need the numeric video ID, the 19-digit `aweme_id`. Short links need a redirect to resolve, some tools reject share text outright, and a tool that worked on `/video/` links may fail on `?modal_id=` or photo-post `/note/` links. One call to video detail with the link returns the ID and the video's numbers.

## One call per link

[Douyin video detail](/apis/douyin/videos/get/) takes `url` or `id`. Accepted links:

- `https://v.douyin.com/...` short links, resolved on our side;
- `douyin.com/video/<id>` and `douyin.com/note/<id>` (photo posts);
- any douyin.com page with `?modal_id=<id>`, such as search or user pages with a video open;
- iesdouyin.com share pages.

The response has `id` (the aweme_id), `url`, caption, publish time, likes, comments, shares, saves, hashtags, music and duration under `ext` with `view=full`, and the author's sec_uid and name.

## Cost

| Links | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.0025 |
| 500 | 500 | $1.25 |
| 500 links, then 2 comment pages each | 1,500 | $3.75 |

## From share text to ID

```python
import os, re, requests

share = "7.12 复制打开抖音，看看【某某的作品】露营必带清单 https://v.douyin.com/iAbCdEf/ Kjc:/ 08/15"
link = re.search(r"https?://v\.douyin\.com/[\w-]+/?", share).group(0)

item = requests.get(
    "https://api.okdata.online/v1/douyin/get/video",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": link, "fields": "id,text,metrics,author.id,author.name"},
    timeout=60,
).json()["data"]["item"]
print(item["id"])
```

Store the ID. [Comments](/apis/douyin/videos/comments/list/) need it, and later refreshes can call by `id` directly.

## Gotchas

- The endpoint wants a link, not the whole share message; extract it first as above.
- A short link to an account, not a video, belongs to [account profile](/apis/douyin/users/get/), which accepts v.douyin.com links too.
- Deleted or private videos return `not_found`, which is still charged as one call.
- `metrics.views` is usually null: Douyin does not publish play counts on other people's videos.

## Doing it yourself

Resolving a short link is a single redirect: request it without following redirects and read the number from the `Location` header. That is fine for a few links and needs no service. You will still need something to fetch the video's data afterwards, which is where signatures and cookies come back in. For tracking many videos over time, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/linwenqiang/ai-workbench-3/issues/5
- https://github.com/duan602728596/48tools/issues/173

Updated 2026-11-12
