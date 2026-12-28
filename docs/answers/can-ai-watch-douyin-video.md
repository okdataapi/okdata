Canonical page: https://okdata.online/answers/can-ai-watch-douyin-video/

# Can ChatGPT or Claude watch a Douyin video? (2026)

> Pasting a Douyin link does not give an AI the footage. Transcribe the spoken words, add the caption, counts and comments, and a model can summarize it. What each step costs.

**Short answer: **Not from a link: the model gets a page it cannot play. But the spoken words can be turned into text first: the okdata [Douyin transcript endpoint](/apis/douyin/videos/transcript/get/) takes a video ID and returns the full text plus timed segments for $0.06 a video (up to 30 minutes). Caption, hashtags, author and counts come from video detail at $0.0025, and comments at $0.0025 a page.

People paste a Douyin link into a chat and ask for a summary. What comes back is often a refusal or, worse, a confident summary guessed from the link text. The model never saw the video. A Douyin page is an app shell that loads the player with scripts, and a tool that fetches the page usually gets only that shell. On the API side, both Anthropic's and OpenAI's vision docs list image formats (JPEG, PNG, WebP, GIF) as visual input, and Claude's notes that only the first frame of an animation is used. Whether a chat app accepts an uploaded video file depends on the product and plan and changes often, so check its help pages; a Douyin link is not a file either way.

## What a model can read about a Douyin video

| What | Where it comes from | Field |
|---|---|---|
| Caption and hashtags | [Video detail](/apis/douyin/videos/get/) | `text`, `hashtags` |
| Author | Video detail | `author.name`, `author.id` |
| Likes, comments, shares, saves | Video detail | `metrics.*` (plays are not public) |
| Posted, length, soundtrack | Video detail | `published_at`, `ext.duration_ms` and `ext.music` with `view=full` |
| What viewers say | [Video comments](/apis/douyin/videos/comments/list/) | `text`, `likes`, `ip_location`, hottest first |
| The pictures of a photo post (图文) | Video detail | `images`, which a vision model can look at |

That is often enough for the real question behind "watch this": what is the video about, how did it do, and what do people think of it. Comments carry much of the answer, because Douyin captions are short.

The spoken words come from the [transcript endpoint](/apis/douyin/videos/transcript/get/) (`text`, plus `segments` with start and end seconds). What is still missing is the picture: on-screen text, products and shots. okdata does not return Douyin video files, and the transcript covers speech only.

## Doing it through MCP

Connect the okdata MCP server (https://api.okdata.online/mcp) to Claude, ChatGPT or another MCP client and ask in plain words: "Look up this Douyin video and its top comments, then tell me what the audience liked and complained about." The model calls video detail and comments itself.

| Request | Calls | Cost |
|---|---|---|
| Video detail only | 1 | $0.0025 |
| Detail plus two comment pages | 3 | $0.0075 |
| 20 videos, same depth | 60 | $0.15 |

## Example: build the context yourself

```python
import os, requests

API, H = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
link = "https://v.douyin.com/iRk7pQe/"

v = requests.get(API + "/v1/douyin/get/video", headers=H, timeout=60,
                 params={"url": link, "view": "full"}).json()["data"]["item"]
c = requests.get(API + "/v1/douyin/list/video_comments", headers=H, timeout=60,
                 params={"id": v["id"], "fields": "text,likes"}).json()["data"]["items"]

context = (f"Caption: {v['text']}\nHashtags: {v['hashtags']}\nAuthor: {v['author']['name']}\n"
           f"Likes {v['metrics']['likes']}, comments {v['metrics']['comments']}, saves {v['metrics']['favorites']}\n"
           "Top comments:\n" + "\n".join(f"- ({x['likes']}) {x['text']}" for x in c))
print(context)   # paste into any model, or send it with your own API call
```

## When you need the spoken words

Call the [Douyin transcript endpoint](/apis/douyin/videos/transcript/get/) with the video ID: $0.06 a video, up to 30 minutes long. A video transcribed once is kept, so asking again is faster and billed the same. On 27 November 2026 we transcribed four popular Douyin videos on choosing a down jacket (34 seconds to 2 minutes); each took 9 to 39 seconds, and a fifth returned no result this time and was not charged. A slow one can take close to five minutes, so give the request a 330-second timeout. Speech recognition swaps sound-alike characters, so tell the model the text is a machine transcript. The full walkthrough is in [turning Douyin and RedNote videos into text](/answers/douyin-xiaohongshu-video-to-text/).

- Creators and agencies usually have the script too, and it is exact.
- On YouTube the transcript is available directly; see [summarising a YouTube video with Claude](/answers/summarize-youtube-video-claude/).

For wiring Douyin data into either assistant, see [Claude and Douyin data through MCP](/answers/claude-douyin-data-mcp/) and [connecting ChatGPT to Douyin data](/answers/chatgpt-douyin-xiaohongshu-data/).

## Endpoints used

- [Douyin video transcript](https://okdata.online/apis/douyin/videos/transcript/get/) `douyin.videos.transcript.get`: $0.06 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Why is my Douyin video transcript empty or gibberish?](https://okdata.online/answers/douyin-transcript-empty-or-garbled/)
- [What is Douyin's a_bogus parameter, and do I need to generate it to get Douyin data?](https://okdata.online/answers/douyin-a-bogus-signature/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can a company outside China get Douyin data in English?](https://okdata.online/answers/douyin-data-outside-china-english/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

- [Claude vision docs: supported formats are JPEG, PNG, GIF and WebP images; animations use the first frame](https://platform.claude.com/docs/en/build-with-claude/vision) (read 2026-11-12)
- [OpenAI images and vision guide: image input file types](https://developers.openai.com/api/docs/guides/images-vision) (read 2026-11-12)
- [Whisper: open-source speech recognition](https://github.com/openai/whisper) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://community.openai.com/t/allow-chatgpt-to-watch-authorized-videos-for-storytelling-video-analysis/1388052
- https://github.com/ruanyf/weekly/issues/9229

Updated 2026-11-27
