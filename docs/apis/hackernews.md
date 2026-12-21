# Hacker News API

> Y Combinator's tech news community: the front page, Ask HN and Show HN, story search with points and comment counts, and a story's comment thread.

Canonical page: https://okdata.online/apis/hackernews/

5 endpoints, $0.009 to $0.035 per call. Region: Global. No Hacker News login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Hacker News front page](https://okdata.online/apis/hackernews/stories/trending/) | `hackernews.trending.stories` | Post[] | $0.012 per call · about 30 posts per page |
| [Hacker News Ask HN posts](https://okdata.online/apis/hackernews/stories/ask/list/) | `hackernews.list.ask_stories` | Post[] | $0.009 per call · about 20 posts per page |
| [Hacker News Show HN posts](https://okdata.online/apis/hackernews/stories/show/list/) | `hackernews.list.show_stories` | Post[] | $0.009 per call · about 20 posts per page |
| [Hacker News story search](https://okdata.online/apis/hackernews/stories/search/) | `hackernews.search.stories` | Post[] | $0.009 per call · about 20 posts per page |
| [Hacker News story comments](https://okdata.online/apis/hackernews/stories/comments/list/) | `hackernews.list.story_comments` | Comment[] | $0.035 per call · about 100 comments per page |

## Good for

- Trend research: `hackernews.trending.stories`, `hackernews.list.ask_stories`, `hackernews.list.show_stories`
- Word of mouth: `hackernews.list.ask_stories`, `hackernews.search.stories`, `hackernews.list.story_comments`
- Competitor monitoring: `hackernews.list.show_stories`, `hackernews.search.stories`
