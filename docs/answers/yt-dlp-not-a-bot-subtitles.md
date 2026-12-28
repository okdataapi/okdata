Canonical page: https://okdata.online/answers/yt-dlp-not-a-bot-subtitles/

# yt-dlp says "Sign in to confirm you're not a bot". How do I get YouTube subtitles without cookies?

> When yt-dlp is bot-challenged on a VPS, get YouTube subtitles and video metadata over an API instead, with no cookies or account at risk. Cost, code and limits.

**Short answer: **If you only need the words and the numbers, skip the download: the YouTube transcript endpoint returns the subtitles with timestamps for $0.005, and okdata's YouTube video detail returns title, description, tags, views and likes for $0.005. No cookies, no signed-in account, nothing runs from your server's IP.

A nightly job runs `yt-dlp --write-auto-subs --skip-download` on a VPS to collect subtitles for a research corpus. One morning every video fails with *Sign in to confirm you're not a bot*. The usual fix is `--cookies-from-browser`, and yt-dlp's own maintainers have discussed warning users that the account behind those cookies can be banned. For a subtitle job, putting a real Google account at risk is a poor trade.

Most subtitle jobs never needed the video file. They need the text and a few facts about the video, and both are available without a download.

## What replaces which yt-dlp output

| yt-dlp gives you | Use instead | Price |
|---|---|---|
| `.vtt` / `.srt` subtitles | [YouTube video transcript](/apis/youtube/videos/transcript/get/) | $0.005 |
| `title`, `description`, `tags`, `view_count`, `like_count`, `duration` | [YouTube video detail](/apis/youtube/videos/get/) | $0.005 |
| Both, for 100 videos | 200 calls | $1.00 |

Detail returns tags as `hashtags`. Add `view=full` to get `ext.duration_ms`.

## Write a .vtt file like yt-dlp did

```python
import os, requests

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def ts(sec):
    ms = int(round(sec * 1000))
    return f"{ms // 3_600_000:02}:{ms // 60_000 % 60:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"

def save_vtt(video_id, lang="en"):
    body = requests.get(f"{API}/youtube/videos/transcript/get", headers=H,
                        params={"id": video_id, "lang": lang}, timeout=60).json()
    if body["code"] != "ok":
        print(video_id, body["code"])  # not_found = no captions, still charged
        return
    t = body["data"]["item"]
    cues = [f"{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}" for s in t["segments"]]
    with open(f"{video_id}.{t['lang']}.vtt", "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n" + "\n\n".join(cues) + "\n")

save_vtt("dQw4w9WgXcQ")
```

## What you give up

- No media. If the job needs the video or audio file itself, this does not replace yt-dlp.
- One track per call, in your preferred `lang` when the video has it. Check the returned `lang`.
- No flag for manual versus automatic captions.
- Videos without captions return `not_found` and are still charged as one call; there is no speech-to-text.
- The ID goes in as `id`; links are not accepted on this endpoint.

## When yt-dlp is still the right tool

- You need the media file. Run yt-dlp from a home connection, or accept the cookie risk with a spare account.
- Small, occasional batches from a residential IP usually pass the check.
- Subtitles for your own channel can come from YouTube Studio or the official Data API, since you own the videos.

For whole lists and costs, see the [video transcript solution page](/solutions/transcripts/).

## Endpoints used

- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`: $0.005 per call
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How do I let Claude read and summarize a YouTube video?](https://okdata.online/answers/summarize-youtube-video-claude/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Transcript API](https://okdata.online/roles/transcripts-get/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/yt-dlp/yt-dlp/issues/15106
- https://github.com/yt-dlp/yt-dlp/issues/13831
- https://github.com/Panniantong/Agent-Reach/issues/774

Updated 2026-11-12
