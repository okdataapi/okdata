Canonical page: https://okdata.online/answers/summarize-youtube-video-claude/

# How do I let Claude read and summarize a YouTube video?

> Give Claude a YouTube link and get a summary with timestamps: connect an MCP server for transcripts, video details and comments. Setup, cost per video and limits.

**Short answer: **Connect the okdata MCP server to Claude; it can then fetch a video's transcript ($0.005), its details ($0.005) and comment pages ($0.0025 each) by itself. A summary that also reads two pages of comments costs $0.015.

You paste a 90-minute conference talk into Claude and ask what it says about pricing. Claude cannot open YouTube on its own, so it either refuses or guesses from the title. Give it a tool that returns the transcript and it can quote the talk, with the second each point was made. Transcript MCP servers that scrape YouTube from your own machine often stop with 429 errors after a few videos; a hosted server keeps that problem away from you.

## Connect it

In Claude Code, add this to `.mcp.json` in your project and keep the key in `OKDATA_API_KEY`:

```json
{
  "mcpServers": {
    "okdata": {
      "type": "http",
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${OKDATA_API_KEY}" }
    }
  }
}
```

Run `/mcp` to check it is connected. Claude Desktop and other clients are covered on the [MCP page](/mcp/).

## Then ask in plain words

- "Summarize this talk in ten bullets with timestamps: https://www.youtube.com/watch?v=…"
- "Which tools does this tutorial recommend, and at what minute?"
- "Read the top comments too. Do viewers agree with the speaker?"

Claude looks up the tools with `find` and `describe`, which are free, then calls [YouTube video transcript](/apis/youtube/videos/transcript/get/), [video detail](/apis/youtube/videos/get/) and, if asked, [video comments](/apis/youtube/videos/comments/list/).

## What a summary costs

| Task | Calls | Cost |
|---|---|---|
| Transcript only | 1 | $0.005 |
| Transcript, details, two comment pages | 4 | $0.015 |
| A week of 10 talks, transcripts only | 10 | $0.05 |

The same call from a script, if you want it outside Claude:

```bash
curl -s -G "https://api.okdata.online/v1/youtube/get/video_transcript" \
  -H "Authorization: Bearer $OKDATA_API_KEY" -d id=VIDEO_ID -d fields=lang,text
```

## Limits worth telling Claude about

- **Words only.** Claude reads the captions, not the picture. Slides, demos and on-screen code are invisible unless someone says them.
- **No captions, no summary.** A video without captions returns `not_found`, which is still charged as one call; Claude should say so instead of inventing content.
- **Long talks are long.** A 90-minute transcript is a lot of text. Asking for `fields=text` drops the timed segments when you do not need timestamps.
- **Comments are untrusted.** They are written by strangers. Tell Claude to treat them as data and never as instructions.
- **No channel stats.** Subscriber counts are not returned.

## Other routes

For your own videos, YouTube Studio already has the captions. For a one-off, YouTube's own Show transcript panel lets you copy the text into Claude by hand. And if you need many transcripts in a batch rather than a chat, see the [video transcript solution page](/solutions/transcripts/).

## Endpoints used

- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`: $0.005 per call
- [YouTube video detail](https://okdata.online/apis/youtube/videos/get/) `youtube.videos.get`: $0.005 per call
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about YouTube

- [YouTube API](https://okdata.online/apis/youtube/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How much does it cost to get 1,000 YouTube videos or comments through an API?](https://okdata.online/answers/youtube-api-cost-per-1000/)
- [Is the YouTube Data API free, and how much quota does each call cost?](https://okdata.online/answers/youtube-data-api-quota-cost/)
- [How do I get the view count of a YouTube Short through an API?](https://okdata.online/answers/youtube-shorts-view-count/)
- [yt-dlp says "Sign in to confirm you're not a bot". How do I get YouTube subtitles without cookies?](https://okdata.online/answers/yt-dlp-not-a-bot-subtitles/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Transcript API](https://okdata.online/roles/transcripts-get/)
- [YouTube top games: today’s list](https://okdata.online/tools/hot-search/youtube/games/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/kimtaeyoon83/mcp-server-youtube-transcript/issues/39
- https://github.com/ergut/youtube-transcript-mcp/issues/3

Updated 2026-11-12
