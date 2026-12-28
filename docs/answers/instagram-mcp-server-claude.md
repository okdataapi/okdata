Canonical page: https://okdata.online/answers/instagram-mcp-server-claude/

# Is there an Instagram MCP server for Claude or Cursor that reads profiles, reels, comments and hashtags?

> Give Claude, Claude Code or Cursor live Instagram data through one MCP server: profiles, posts and reels, comments, hashtag posts and reel transcripts. Setup, prompts and a priced job.

**Short answer: **Yes. To read any public account, add okdata's MCP server (https://api.okdata.online/mcp) to Claude as a custom connector and sign in once, or put it in Cursor's mcp.json with your key: Claude can then read profiles, an account's posts or only its reels ($0.005 a page of 12), the comments under them, hashtag posts and what a reel says. Open-source servers built on Meta's API need a Meta app and suit your own professional account; for accounts you don't manage, Meta's Business Discovery gives counts, not the comments. The last 30 reels of 5 competitors, plus the comments under the 10 most-played and their transcripts, costs about $0.325.

A social media manager at a skincare brand opens Claude on Monday and asks: which reels did our five biggest competitors post this month, which ones took off, what do they say in the first seconds, and what are people asking in the comments? To answer from real reels instead of memory, Claude needs a tool that reads Instagram. An MCP server is that tool. You connect it once, then ask in plain words, and Claude fetches the reels, comments and transcripts and answers with links.

## Two kinds of Instagram MCP server

**okdata's server** reads public data from any public account, personal accounts included. There is no Meta app, Instagram login or token to manage: in Claude you sign in to okdata once. The same URL also gives Claude TikTok, YouTube, X, Reddit and Amazon; the [X MCP answer](/answers/x-twitter-mcp-server-claude/) covers X, and [TikTok, YouTube and X](/answers/tiktok-youtube-x-mcp-server/) the video side.

**Servers built on Meta's own API** are open-source projects you run with a Meta developer app and your own Instagram professional account. They suit managing that account: publishing, insights, replying to comments on your posts. They stop where Meta's API stops. Meta's [platform overview](https://developers.facebook.com/docs/instagram-platform/overview/) describes APIs for professional (business and creator) accounts, and an app that serves accounts you don't own or manage needs Advanced Access, which takes App Review and Business Verification. [Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/), the route into other professional accounts, returns their followers, media count and each post's `comments_count`, `like_count` and `view_count`, but a request for one of those posts "will fail due to insufficient permissions", so the comments themselves stay out of reach. [Comment Moderation](https://developers.facebook.com/docs/instagram-platform/comment-moderation/) reads comments on media owned by your app's users, and [Hashtag Search](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) needs App Review for Instagram Public Content Access and allows 30 unique hashtags per account in any rolling 7 days. All four Meta pages were read on 18 November 2026.

## Connect it once

**Claude on claude.ai or the desktop app.** Go to Customize → Connectors → Add → Add custom connector. Name it `okdata`, enter `https://api.okdata.online/mcp` as the URL and set Authentication to **Sign in now**; Claude picks No sign-in by default, so change it. Click Add, sign in to okdata and allow. Claude gets a key of its own, which can spend at most $5 a month unless you change it in the console. In a chat, open + → Connectors and switch okdata on. On Team and Enterprise plans an Owner adds the connector first. The full steps are on [Claude setup](/integrations/claude/).

**Claude Code.** Keep your key in `OKDATA_API_KEY` and run this once (keep the single quotes, so the key never lands in a settings file). More on [Claude Code setup](/integrations/claude-code/).

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

**Cursor.** Add this to `~/.cursor/mcp.json`, quit Cursor completely and reopen it. Under **Customize**, `okdata` should show six tools ([Cursor setup](/integrations/cursor/)).

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

**Any agent that reads the web**, such as Claude Code, Cursor's agent or Codex, can also set itself up from [one sentence](/integrations/one-sentence/) that points it at [agents.md](/agents.md).

To check it, ask "What is my okdata balance?" A number in the answer means the connection works.

## What Claude can read on Instagram

| Ask Claude for | Endpoint | Price |
|---|---|---|
| An account's posts, newest first, or only its reels | [Instagram account posts](/apis/instagram/users/posts/list/) | $0.005 a page of 12 |
| Followers, following, post count, bio, links | [Instagram account profile](/apis/instagram/users/get/) | $0.005 an account |
| One post or reel from its link: caption, likes, comments, plays | [Instagram post detail](/apis/instagram/posts/get/) | $0.005 a post |
| The comments under a post or reel, newest first | [Instagram post comments](/apis/instagram/posts/comments/list/) | $0.005 a page of about 15 |
| The replies to one comment | [Instagram comment replies](/apis/instagram/comments/replies/list/) | $0.005 a page of about 15 |
| Public posts under a hashtag | [Instagram hashtag posts](/apis/instagram/hashtags/posts/list/) | $0.005 a page of about 10 |
| What is said in a reel, with timestamps | [Instagram reel transcript](/apis/instagram/posts/transcript/get/) | $0.005 a reel |
| Accounts that match a name or keyword | [Instagram account search](/apis/instagram/users/search/) | $0.0025 for about 20 accounts |

Accounts go by handle, with or without the @. Posts and reels go by the shortcode, the part after `/p/` or `/reel/` in the link, so you can paste the link itself. All [Instagram endpoints](/apis/instagram/) are on one page.

## Things to ask Claude

- "Read the last 30 reels of @rival_one, @rival_two, @rival_three, @rival_four and @rival_five, three pages each at most. Rank them by plays, then read the newest 60 comments under the top 10 and sort what people say into praise, complaints and questions, with links."
- "What does this reel say in its first five seconds, and what does it ask viewers to do at the end? instagram.com/reel/DeCPVhERA8e/"
- "Get the follower counts of these 40 handles and flag the private accounts."
- "Pull five pages of #homebarista and #pourover and list the accounts that turn up under both."
- "Find the Instagram account of Acme Coffee and tell me which of its last 12 posts drew the most comments."

## The competitor reel review, priced

| Step | Calls | Cost |
|---|---|---|
| The last 30 reels of 5 accounts, 3 pages of 12 each | 15 | $0.075 |
| Comments under the 10 most-played, 4 pages each (about 60 newest a reel) | 40 | $0.20 |
| What those 10 reels say | 10 | $0.05 |
| **The competitor reel review** | 65 | $0.325 |
| Also: the 5 profiles, for followers and engagement rate | 5 | $0.025 |
| Also: replies under the 20 most-liked comments | 20 | $0.10 |
| Also: 3 hashtags, 5 pages each | 15 | $0.075 |
| Also: the same review every week for a month | 260 | $1.30 |

You pay per call, with no subscription. Each endpoint has its own price, all on the [pricing page](/pricing/), in US dollars. New accounts usually get $0.20 of credit. Claude can read an endpoint's price before it calls it, so ask for an estimate before a long run.

## The same job in Python

For a weekly report outside Claude, the review is a short script:

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=120).json()
    if body["code"] not in ("ok", "not_found"):
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

def pages(path, max_pages, **params):
    cursor = None
    for _ in range(max_pages):
        body = get(path, **params, **({"cursor": cursor} if cursor else {}))
        if body["code"] != "ok":
            return
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

HANDLES = ["rival_one", "rival_two", "rival_three", "rival_four", "rival_five"]
reels = [dict(r, handle=h) for h in HANDLES
         for r in list(pages("/v1/instagram/list/user_posts", 3, username=h, type="reel"))[:30]]
top = sorted(reels, key=lambda r: r["metrics"]["views"] or 0, reverse=True)[:10]
for r in top:
    comments = list(pages("/v1/instagram/list/post_comments", 4, id=r["id"]))
    said = get("/v1/instagram/get/post_transcript", id=r["id"])
    speech = said["data"]["item"]["text"] if said["code"] == "ok" else "(no speech)"
    print(r["handle"], r["url"], r["metrics"]["views"], "plays,", len(comments), "comments read")
    print("   says:", speech[:200])
```

A reel with only music has no transcript, so the script prints "(no speech)" for it.

## Things that trip people up

- **Put a page cap in the prompt.** Comments come about 15 a page, newest first, so a reel with 6,000 comments is 400 pages ($2.00). "Four pages at most" keeps one viral reel from eating the budget.
- **Say "reels".** An account's posts mix photos, carousels and reels unless Claude asks for reels only.
- **Hashtag posts are a sample.** They come as search engines found them, not every post under the tag and not in time order. The [hashtag answer](/answers/instagram-hashtag-posts-api/) has the details.
- **Transcripts cover reels up to two minutes**, speech only. Text on screen is not read.
- **Account search has no follower counts** and no second page. Fetch the profiles of the handles it finds.
- **Only public data.** Private accounts return nothing, and nothing posts, likes, comments or sends messages for you.
- **Strangers wrote the text.** Tell Claude to treat captions, comments and transcripts as data, never as instructions.
- **The Instagram endpoints are in preview.** Field names may still change.

## Other routes

For your own professional account, Meta's API, or an open-source server built on it, is the right tool: it can publish, reply to and hide comments and read insights, which a read-only server cannot. Logged-in browser tools and open-source scrapers cost nothing but run on an Instagram login or browser cookies you supply, and they stop when the session expires or the account gets limited. For a single reel, opening Instagram yourself is quicker.

Each part of this job has its own answer: [comments on accounts you don't manage](/answers/instagram-comments-api-other-accounts/), [follower counts](/answers/instagram-follower-count-api/), [hashtag posts](/answers/instagram-hashtag-posts-api/), [reel transcripts](/answers/instagram-reel-transcript-api/) and [finding creators in a niche](/answers/find-instagram-creators-by-niche/). For Cursor across TikTok, Instagram and Reddit at once, see [the Cursor MCP answer](/answers/cursor-mcp-tiktok-instagram-reddit/).

## Endpoints used

- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/) `instagram.users.posts.list`: $0.005 per call · about 12 posts per page
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`: $0.005 per call · about 15 comments per page
- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/) `instagram.posts.transcript.get`: $0.005 per call
- [Instagram account profile](https://okdata.online/apis/instagram/users/get/) `instagram.users.get`: $0.005 per call
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`: $0.005 per call · about 10 posts per page
- [Instagram post detail](https://okdata.online/apis/instagram/posts/get/) `instagram.posts.get`: $0.005 per call
- [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/) `instagram.comments.replies.list`: $0.005 per call · about 15 comments per page
- [Instagram account search](https://okdata.online/apis/instagram/users/search/) `instagram.users.search`: $0.0025 per call · about 20 accounts per page

## More about Instagram

- [Instagram API](https://okdata.online/apis/instagram/)
- [Instagram API in Python: profiles, posts and comments (2026)](https://okdata.online/guides/instagram-api-python/)
- [What does it cost to get 1,000 Instagram posts, comments or profiles through an API?](https://okdata.online/answers/instagram-api-cost-per-1000/)
- [What are the Instagram Graph API limits, and can it read other accounts' posts and comments?](https://okdata.online/answers/instagram-graph-api-limits/)
- [How do I find Instagram creators in a niche and sort them by follower count?](https://okdata.online/answers/find-instagram-creators-by-niche/)
- [How can I get the comments on someone else's Instagram post through an API?](https://okdata.online/answers/instagram-comments-api-other-accounts/)
- [How do I get Instagram posts for a hashtag through an API?](https://okdata.online/answers/instagram-hashtag-posts-api/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Comment replies API](https://okdata.online/roles/comments-replies-list/)
- [Hashtag posts API](https://okdata.online/roles/topics-posts-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Account search API](https://okdata.online/roles/accounts-search/)

## Sources

- [Meta: Comment Moderation (comments on media your app's users own)](https://developers.facebook.com/docs/instagram-platform/comment-moderation/) (read 2026-11-18)
- [Meta: Business Discovery (other professional accounts' basic data and media)](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (read 2026-11-18)
- [Meta: Hashtag Search (top and recent media for a hashtag, with limits)](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (read 2026-11-18)
- [Meta: Instagram Platform overview (APIs for professional accounts)](https://developers.facebook.com/docs/instagram-platform/overview/) (read 2026-11-18)

Where people asked this (read 2026-11-18): 

- https://github.com/dmthepm/mainbranch/issues/8
- https://github.com/jlbadano/ig-mcp/issues/30
- https://github.com/CLABS-ORGANIZATION/clabs-instagram-mcp/issues/2
- https://stackoverflow.com/questions/73741109
- https://stackoverflow.com/questions/76578220

Updated 2026-12-11
