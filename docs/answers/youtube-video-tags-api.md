Canonical page: https://okdata.online/answers/youtube-video-tags-api/

# How can I get a YouTube video's tags and description with an API?

> Read the hidden tags and full description of any public YouTube video, then compare the tags top videos in your niche use. Price per video and a Python example.

**Short answer: **okdata's YouTube video detail returns the uploader's tags in the hashtags field and the full description in text, for $0.005 per video. To study a niche, search first: one search page plus details for its top 20 videos costs $0.105.

YouTube hides a video's tags from viewers, which is why browser extensions that reveal them are so popular. If you are planning videos about home espresso and want to see which tags and description patterns the 20 most-viewed videos use, an extension means 20 clicks and a lot of copying. Two calls in a loop do it in seconds.

## Where tags and descriptions live

[YouTube video detail](/apis/youtube/videos/get/) takes a link or an ID and returns:

- `hashtags`: the tags the uploader set on the video (YouTube calls them keywords). Hashtags typed into the description stay part of the description text.
- `text`: the full description, including links, chapters and sponsor lines.
- `title`, `published_at`, `metrics.views`, `metrics.likes`, `metrics.comments`, and the channel's name and handle.
- With `view=full`: `ext.genre` (the category), `ext.duration_ms` and `ext.is_paid_promotion`.

## Count the tags across a niche

```python
import os, requests
from collections import Counter

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

hits = get("youtube/videos/search", query="home espresso", sort="most_viewed")["items"][:20]
tags = Counter()
for v in hits:
    video = get("youtube/videos/get", id=v["id"], fields="title,hashtags")["item"]
    tags.update(t.lower() for t in (video["hashtags"] or []))

for tag, n in tags.most_common(25):
    print(f"{n:>2}  {tag}")
```

## Cost

| Job | Calls | Cost |
|---|---|---|
| Tags of one video | 1 | $0.005 |
| Top 20 videos for one topic | 1 search + 20 | $0.105 |
| Five topics, 20 videos each | 5 + 100 | $0.525 |

Search results do not carry tags, so the detail call is the one that matters.

## What to expect

- Plenty of popular videos have no tags at all, and `hashtags` comes back empty or null. YouTube itself says tags play a small role in discovery, so read them as a hint about how a creator thinks, not a ranking formula.
- Descriptions often matter more: the first two lines, chapter markers and links are all in `text`.
- Channel subscriber counts are not returned.
- A deleted or private video returns `not_found`, which is still charged as one call.

## Alternatives

- **Official Data API.** `videos.list` with `part=snippet` returns `tags` and the description for 1 quota unit per call of up to 50 videos. With a Google key and a list you already have, it is the cheaper route.
- **Tag-viewer extensions.** Fine for checking a single video by eye.
- **Reading the page source.** It works until YouTube changes the markup, which is why scrapers like that break.

For broader topic research across YouTube and other platforms, see the [content research solution page](/solutions/content-research/).

## Endpoints used

- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call
- [YouTube video search](https://okdata.online/apis/youtube/videos/search/) `youtube.videos.search`: $0.005 per call · about 20 videos per page

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [Is there a YouTube search API without the 100-searches-a-day limit, and can it search inside one channel?](https://okdata.online/answers/youtube-video-search-api/)
- [YouTube video ID, channel ID (UC…) and @handle: what is each?](https://okdata.online/answers/youtube-video-channel-id-handle/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/16276997
- https://stackoverflow.com/questions/63980022

Updated 2026-11-12
