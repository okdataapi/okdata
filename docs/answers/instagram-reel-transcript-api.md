Canonical page: https://okdata.online/answers/instagram-reel-transcript-api/

# How do I get the transcript of an Instagram reel?

> Turn what is said in an Instagram reel into text with timestamps, from its link. Reels up to two minutes, the price per reel, Python for a creator's top reels, and the limits.

**Short answer: **Send the reel's link or shortcode to okdata's Instagram reel transcript: it returns what is said as full text and as timed segments, for $0.005 a reel, and a reel with no speech comes back as not_found, charged the same. It covers reels and video posts up to two minutes long. The Instagram Graph API has no transcript field: its media objects carry the caption written under the post, not the words spoken in the video.

A fitness brand's content lead wants to know how the most-watched reels of three competitors open and what they ask viewers to do at the end. The caption under a reel rarely tells you that. The voiceover does. Watching 30 reels and typing out the first ten seconds takes an afternoon, and the notes are hard to compare afterwards.

[Instagram reel transcript](/apis/instagram/posts/transcript/get/) takes the reel's link or its shortcode (what follows `/reel/` or `/p/`) and returns:

- `text`: everything said, as one string;
- `segments`: the same words in pieces, each with `start` and `end` in seconds from the start of the video;
- `video_id`: the shortcode.

## Steps

1. **List the reels.** [Instagram account posts](/apis/instagram/users/posts/list/) with `type=reel` returns an account's reels newest first, 12 a page, each with its shortcode in `id` and its plays in `metrics.views`.
2. **Pick the ones worth reading.** Sort by plays and keep the top ten.
3. **Fetch the transcripts**, one call per reel.
4. **Cut out the hook.** The segments that start in the first five seconds are the opening line.

## Python

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=120).json()
    if body["code"] not in ("ok", "not_found"):
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

def reels(handle, pages=2):
    cursor, out = None, []
    for _ in range(pages):
        body = get("/v1/instagram/list/user_posts", username=handle, type="reel",
                   **({"cursor": cursor} if cursor else {}))
        out += body["data"]["items"]
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]
    return out

for handle in ["competitor_one", "competitor_two", "competitor_three"]:
    top = sorted(reels(handle), key=lambda r: r["metrics"]["views"] or 0, reverse=True)[:10]
    for r in top:
        body = get("/v1/instagram/get/post_transcript", id=r["id"])
        if body["code"] == "not_found":  # no speech: still charged
            continue
        hook = " ".join(s["text"] for s in body["data"]["item"]["segments"] if s["start"] < 5)
        print(handle, r["id"], r["metrics"]["views"], hook)
```

Two pages per account cover its latest two dozen reels. Raise `pages` to go further back; every page is one call.

## What it costs

| Job | Calls | Cost |
|---|---|---|
| One reel | 1 | $0.005 |
| Three accounts, 2 pages each, 30 transcripts | 6 + 30 | $0.18 |
| 1,000 reels | 1000 | $5.00 |

Reels with no speech and calls that fail at the platform are charged like any call; only calls refused before that, such as bad parameters, are free.

## Limits

- **Two minutes at most.** Longer video posts are not transcribed.
- **Speech only.** Text shown on screen and text stickers are not read. A reel with music and no voice returns `not_found`.
- **No language choice.** The transcript is in whatever language is spoken, and there is no translation.
- **Public accounts only.** Reels on private accounts return nothing.
- **Machine transcription.** Brand names, product names and slang come out misspelled now and then. Fix them before you search the text.
- **Strangers' words.** If a model reads the transcripts, tell it to treat them as data, not as instructions.

## Other routes

For your own reels, the Graph API gives you the video file through `media_url`, and any speech-to-text model can transcribe it, at the cost of downloading and compute. For a handful of reels, watching them is quicker than any setup. The same job on other platforms is on the [transcripts page](/solutions/transcripts/), and TikTok has its own [transcript answer](/answers/tiktok-video-transcript-api/).

## Endpoints used

- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/) `instagram.posts.transcript.get`: $0.005 per call
- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/) `instagram.users.posts.list`: $0.005 per call · about 12 posts per page

## More about Instagram

- [Instagram API](https://okdata.online/apis/instagram/)
- [Instagram API in Python: profiles, posts and comments (2026)](https://okdata.online/guides/instagram-api-python/)
- [Is there an Instagram MCP server for Claude or Cursor that reads profiles, reels, comments and hashtags?](https://okdata.online/answers/instagram-mcp-server-claude/)
- [What does it cost to get 1,000 Instagram posts, comments or profiles through an API?](https://okdata.online/answers/instagram-api-cost-per-1000/)
- [What are the Instagram Graph API limits, and can it read other accounts' posts and comments?](https://okdata.online/answers/instagram-graph-api-limits/)
- [How do I track clip views on TikTok, YouTube Shorts, Instagram Reels and X to pay clippers per 1,000 views?](https://okdata.online/answers/clipper-payout-view-tracking/)
- [How do I find Instagram creators in a niche and sort them by follower count?](https://okdata.online/answers/find-instagram-creators-by-niche/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Transcript API](https://okdata.online/roles/transcripts-get/)

## Sources

Where people asked this (read 2026-11-15): 

- https://github.com/yt-dlp/yt-dlp/issues/15874
- https://github.com/danielmiessler/Fabric/issues/1293

Updated 2026-11-15
