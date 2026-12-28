Canonical page: https://okdata.online/answers/youtube-transcript-language/

# How do I get a YouTube transcript in a specific language?

> Ask for a YouTube transcript in your preferred language, check which language actually came back, and translate the rest yourself. Price per video and Python code.

**Short answer: **Pass lang (for example en or es) to okdata's YouTube transcript endpoint; it returns that track when the video has one, and the response carries a lang field you can check before storing the text. Each transcript costs $0.005, so check lang before asking again, and translate the segments yourself when the video only has another language.

Say you track 50 Spanish-language cooking channels for a US food brand, and your team reads English. Some of those videos carry an English caption track, most only have Spanish. You want English wherever YouTube has it and a clean signal for the rest, without paying twice per video.

## Asking for a language

[YouTube video transcript](/apis/youtube/videos/transcript/get/) takes `id` (the 11-character video ID) and an optional `lang` with a language code such as `en`, `es` or `ja`. Treat `lang` as a preference, not a promise. Which tracks a video offers is up to the creator and YouTube, so the transcript you get back carries its own `lang`. Read it every time before you store the text under a language.

## A pattern that pays once per video

```python
import os, requests

API = "https://api.okdata.online/v1/youtube/get/video_transcript"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def transcript(video_id, want="en"):
    body = requests.get(API, headers=H, params={"id": video_id, "lang": want}, timeout=60).json()
    if body["code"] == "not_found":
        return None                      # no captions at all; still charged
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    t = body["data"]["item"]
    t["needs_translation"] = t["lang"].split("-")[0] != want
    return t

t = transcript("VIDEO_ID", want="en")
if t and t["needs_translation"]:
    print("Got", t["lang"], "- translate", len(t["segments"]), "segments")
```

Translate segment by segment, not the whole `text`, and the `start` and `end` timings stay valid for quotes and subtitles.

## Cost

| Plan | Calls | Cost |
|---|---|---|
| 50 videos, one language request each | 50 | $0.25 |
| Same 50 videos, a second language asked for every video | 100 | $0.50 |
| 1,000 videos | 1000 | $5.00 |

Every returned transcript is a charged call, even when it came back in a different language than you asked for. That is why the code above asks once and translates locally instead of looping through codes.

## Gotchas

- Use the language part of the code when you compare (`en-US` and `en` are the same language for most work).
- On videos with several caption tracks, the `lang` label can name the video's first listed track rather than the one you got. When the language decides what happens next, run a language detector on a few segments as a cross-check.
- The response does not mark whether a track was uploaded or generated automatically.
- Videos with no captions return `not_found`, charged like a transcript. There is no speech-to-text step.
- If you come from youtube-transcript-api: its `find_transcript` expects a list of codes, and translated tracks fail for some videos. Here you send one code and compare.

## Other routes

- On your own channel, YouTube Studio and the official Data API can add or download caption tracks in any language you upload.
- For a handful of videos, YouTube's player can show auto-translated captions to a human reader for free.
- When quality matters, a professional translation of the transcript beats any automatic track.

More on batch transcript work is on the [video transcript solution page](/solutions/transcripts/).

## Endpoints used

- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`: $0.005 per call

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [How do I build a RAG chatbot over YouTube video transcripts?](https://okdata.online/answers/youtube-transcripts-rag-chatbot/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [How do I download transcripts for hundreds of YouTube videos at once?](https://okdata.online/answers/bulk-youtube-transcripts/)
- [How do I let Claude read and summarize a YouTube video?](https://okdata.online/answers/summarize-youtube-video-claude/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Transcript API](https://okdata.online/roles/transcripts-get/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/jdepoix/youtube-transcript-api/issues/572
- https://github.com/jdepoix/youtube-transcript-api/issues/624

Updated 2026-11-12
