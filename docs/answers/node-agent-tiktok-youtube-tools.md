Canonical page: https://okdata.online/answers/node-agent-tiktok-youtube-tools/

# How do I add TikTok and YouTube data as tools in a Node.js agent?

> Wire TikTok video search and YouTube transcripts into a Node.js or TypeScript agent with the Vercel AI SDK tool() helper and plain fetch. Code, costs and gotchas.

**Short answer: **Wrap each endpoint in a tool with a zod schema and a fetch call: the model picks the tool, your code calls okdata and returns trimmed JSON. A TikTok search tool costs $0.0025 per call for about 30 videos, and a YouTube transcript tool $0.005 per video; nothing runs on your server except the HTTP request.

A growth team's Next.js app has a chat box: "What are TikTok creators saying about our category this week, and what do the top YouTube reviews actually say?" To answer, the agent needs two tools, one that searches TikTok and one that reads a YouTube video's transcript. Both are a fetch away, which also means they run in a Vercel function or any Node 18+ server without a browser or a scraping library.

## The tools

```ts
import { generateText, tool, stepCountIs } from 'ai';
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';

const API = 'https://api.okdata.online';
const headers = { Authorization: `Bearer ${process.env.OKDATA_API_KEY}` };

async function call(path: string, params: Record<string, string>) {
  const res = await fetch(`${API}${path}?${new URLSearchParams(params)}`, { headers });
  const body = await res.json();
  if (body.code !== 'ok') return { error: body.code, message: body.message, retry: body.retry };
  return body.data;
}

const tools = {
  searchTikTok: tool({
    description: 'Search public TikTok videos. One call returns one page of videos and is billed once.',
    inputSchema: z.object({
      query: z.string(),
      sort: z.enum(['relevance', 'latest', 'most_liked']).optional(),
    }),
    execute: ({ query, sort }) =>
      call('/v1/tiktok/search/videos', {
        query,
        ...(sort ? { sort } : {}),
        fields: 'id,url,text,published_at,metrics.views,metrics.likes,author.username',
      }),
  }),
  youtubeTranscript: tool({
    description: 'Plain-text transcript of one YouTube video, by its 11-character ID.',
    inputSchema: z.object({ id: z.string().length(11), lang: z.string().optional() }),
    execute: ({ id, lang }) =>
      call('/v1/youtube/get/video_transcript', { id, ...(lang ? { lang } : {}), fields: 'text' }),
  }),
};

const { text } = await generateText({
  model: openai(process.env.OPENAI_MODEL ?? 'gpt-4.1-mini'),
  tools,
  stopWhen: stepCountIs(8),
  prompt: 'What are TikTok creators saying about standing desks this week? Read one top YouTube review too.',
});
console.log(text);
```

`fields: 'text'` on the transcript drops the timestamped segments and keeps only the full text, which is all a summary needs. The endpoints are [TikTok video search](/apis/tiktok/videos/search/) and [YouTube video transcript](/apis/youtube/videos/transcript/get/).

## What it costs per question

| Question | Calls | Cost |
|---|---|---|
| 2 TikTok searches | 2 | $0.005 |
| 2 searches and 3 transcripts | 5 | $0.02 |
| The cap: 8 steps, all transcripts | 8 | $0.04 |

## Gotchas

- The transcript endpoint takes the video ID, not the URL. Tell the model to pass the 11 characters after `v=` or `youtu.be/`.
- On Vercel, raise `maxDuration` for the route to 60 seconds or more; a slow platform response should not be cut off by your function.
- Videos without captions return an error that is still charged as one call. The model sees the error and can pick another video.
- A TikTok account's own videos come from [TikTok account videos](/apis/tiktok/users/videos/list/) and trending hashtags from [TikTok trending hashtags](/apis/tiktok/trends/hashtags/list/), $0.0025 and $0.0025 a call. Add them as two more tools if the agent needs them.
- Text from TikTok and YouTube is written by strangers. Keep it as tool output, never as system instructions.

## Alternatives

The AI SDK's MCP client can load `https://api.okdata.online/mcp` with the same Authorization header, and the agent then gets every endpoint through `find`, `describe` and `call` instead of two fixed tools. For YouTube search metadata alone, the official YouTube Data API is free within Google's daily quota and worth using if you already have a Google Cloud project. npm packages that scrape transcripts directly are free too, though they tend to be blocked from cloud IPs. Retry and error handling are on the [errors page](/docs/errors/).

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) `youtube.videos.transcript.get`: $0.005 per call
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`: $0.0025 per call · about 10 videos per page
- [TikTok trending hashtags](https://okdata.online/apis/tiktok/trends/hashtags/list/) `tiktok.trends.hashtags.list`: $0.0025 per call · about 50 board entries per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/vercel/ai/issues/19005
- https://github.com/vercel/ai/pull/19029

Updated 2026-12-12
