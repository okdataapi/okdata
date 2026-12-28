Canonical page: https://okdata.online/answers/youtube-transcripts-disabled/

# What does TranscriptsDisabled mean, and can I still get the YouTube transcript?

> Why youtube-transcript-api raises TranscriptsDisabled, how to tell a YouTube video with no captions from a blocked request, and what to do with captionless videos.

**Short answer: **TranscriptsDisabled means the library found no caption track it could read for that video. Ask a second source to tell a truly captionless video from a blocked request: okdata's YouTube transcript endpoint returns the text for $0.005, or not_found when the video really has no captions.

You run a batch of 200 videos and 30 of them come back with `TranscriptsDisabled`. Some of those videos really have no captions. Others show a CC button in the browser, and people in the youtube-transcript-api tracker report exactly that case. You need to know which is which before you decide what to do with them.

## Two different causes

1. **The video has no caption track.** The creator turned captions off, YouTube has not generated automatic captions yet (new uploads can take a while), or the audio is music with no speech. No tool can return a transcript that does not exist.
2. **The request was answered differently.** When YouTube treats your IP as suspicious, the page your code receives can look like a video without captions. The error says disabled, but the cause is the request.

## A cheap second opinion

Send the same video to [YouTube video transcript](/apis/youtube/videos/transcript/get/). The fetch does not come from your IP, so the answer reflects the video itself:

```bash
curl -s -G "https://api.okdata.online/v1/youtube/get/video_transcript" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=VIDEO_ID -d fields=lang,text
```

A video without captions answers like this. The lookup reached the platform, so it is charged like any call, and the body says so:

```json
{
  "code": "not_found", "request_id": "…",
  "message": "The platform says this does not exist or is not public", "message_zh": "平台上没有这个内容，或不公开",
  "charged": true, "amount": "…", "retry": "no", "retry_after_seconds": null, "param": null,
  "problems": ["No YouTube transcript with that ID was found."],
  "docs_url": "https://okdata.online/docs/errors/#not_found"
}
```

| Outcome | What you pay |
|---|---|
| Transcript returned | $0.005 |
| `not_found`, no captions | $0.005 |
| Timeout or failure at the platform | $0.005 |
| Rate limit or bad parameters | nothing |

So re-checking 30 failed videos costs $0.15 at most. Budget for all 30: a video with no captions costs the same as one with a transcript.

## What to do with the truly captionless ones

- **Recent uploads:** try again in a day. Automatic captions often appear later.
- **Talks and podcasts:** run Whisper or another speech model on audio you are allowed to download. That is the only way to get words out of a video with no track.
- **Tutorials:** look at the description. Many creators paste a script or chapter list there; [YouTube video detail](/apis/youtube/videos/get/) returns it as `text` for $0.005.
- **Your own channel:** upload captions in YouTube Studio, then fetch them again.

## Keep the batch honest

Store the outcome per video: `ok`, `no_captions` or `error`. Retry the errors, schedule the new uploads for later, and send only the rest to speech-to-text. The response never says whether a track was typed by the creator or generated automatically, so treat automatic-caption accuracy with care when you quote.

Batch patterns and costs for whole lists are on the [video transcript solution page](/solutions/transcripts/); every error code is on [errors](/docs/errors/).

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

- https://github.com/jdepoix/youtube-transcript-api/issues/594
- https://github.com/jdepoix/youtube-transcript-api/issues/329
- https://github.com/jdepoix/youtube-transcript-api/issues/553

Updated 2026-11-12
