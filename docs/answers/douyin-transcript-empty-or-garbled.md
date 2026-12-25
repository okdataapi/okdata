Canonical page: https://okdata.online/answers/douyin-transcript-empty-or-garbled/

# Why is my Douyin video transcript empty or gibberish?

> Many Douyin videos have no speech, only music or nothing at all, so a transcript comes back empty or as stray words. A real run on 10 top videos, how to spot it, and the cost.

**Short answer: **Usually because nobody speaks in the video. Speech recognition returns nothing for silent clips, song lyrics for music-only clips, and sometimes a few stray words in the wrong language for background noise. When we transcribed the 10 most-played videos on Douyin's completion board through okdata, one had been deleted, and of the other 9, 3 had no speech, 2 had only a song, and just 4 had people talking. Ten transcripts cost $0.60.

You send a Douyin (抖音) video link for a transcript and get back an empty string, a song, or a short line in French. The transcription didn't break: a lot of Douyin videos simply have nobody talking.

## What we saw on 10 popular videos

On December 8, 2026 we took the 10 most-played videos from Douyin's highest-completion board of December 5 and transcribed them with the open-source [video-to-text](https://github.com/okdataapi/video-to-text) script, $0.60 for all ten.

| Result | Videos | What came back |
|---|---|---|
| People talking | 4 | 36 to 120 Chinese characters |
| Music only | 2 | song lyrics |
| No speech | 3 | nothing, or a few stray words |
| Deleted | 1 | `not_found` |

Two of the four videos with speech were the same news clip posted by two different accounts, and their transcripts were almost word for word the same.

The "stray words" case is worth knowing about: a 12-second pet video with no one speaking came back as a short line of French. Speech recognition tries to hear words in noise, so a very short transcript in a language that doesn't match the video almost always means there was no speech.

## How to handle it

- **Check the length.** Under a few characters per second of video, treat the transcript as "no speech", not as content.
- **Check the language.** A Chinese video that transcribes to another language is noise.
- **Use the caption and hashtags.** For music and silent videos, the post text from [Douyin video details](/apis/douyin/videos/get/) ($0.0025) is the only text there is.
- **Expect deleted videos.** Videos from a board or search a few days old can be gone; a `not_found` still counts as a call.

## The endpoint

| What | Endpoint | Price |
|---|---|---|
| Transcript of a Douyin video | [Douyin video transcript](/apis/douyin/videos/transcript/get/) | $0.06 |

```bash
git clone https://github.com/okdataapi/video-to-text
cd video-to-text
export OKDATA_API_KEY=your_key
python3 video_to_text.py -f links.txt --format json -o out --dry-run
```

`--dry-run` prints the cost before anything runs. New accounts get $0.20 of free credit.

## Endpoints used

- [Douyin video transcript](https://okdata.online/apis/douyin/videos/transcript/get/) `douyin.videos.transcript.get`: $0.06 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can ChatGPT or Claude watch a Douyin video? (2026)](https://okdata.online/answers/can-ai-watch-douyin-video/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [Am I charged when a data API call fails or finds nothing?](https://okdata.online/answers/failed-api-calls-charged-refund/)
- [How do I get transcripts of Douyin and RedNote videos? (2026)](https://okdata.online/answers/douyin-xiaohongshu-video-to-text/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-12-08): 

- https://github.com/okdataapi/video-to-text

Updated 2026-12-08
